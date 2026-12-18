"""
clinician_agent.py — SenGenoScope
Cliniciens virtuels en mode « agent » : l'IA décide elle-même quelles bases interroger
(PubMed, ClinVar, gnomAD, ClinicalTrials.gov, OncoKB, CIViC, PharmGKB, cBioPortal),
lit les résultats, peut relancer une recherche, puis rédige sa réponse.
"""
import os
import logging
from concurrent.futures import ThreadPoolExecutor

import anthropic

from sgs_models import MODEL_MAIN, install_model_fallback
from virtual_clinicians import (
    CLINICIANS,
    fetch_pubmed_context,
    fetch_clinvar_context,
    fetch_gnomad_context,
    fetch_clinical_trials_context,
    fetch_oncokb_context,
    fetch_civic_context,
    fetch_pharmgkb_context,
    fetch_cbioportal_context,
)

install_model_fallback()
AGENT_MODEL = os.environ.get("SGS_AGENT_MODEL") or MODEL_MAIN
SUB_AGENT_STEPS = int(os.environ.get("SGS_SUBAGENT_MAX_STEPS", "2"))
MAX_STEPS = int(os.environ.get("SGS_AGENT_MAX_STEPS", "5"))

TOOLS = [
    {
        "name": "search_pubmed",
        "description": "Search PubMed for scientific articles (most relevant first). Returns PMIDs, years, titles and short abstracts. Use 2 to 5 English keywords (gene, variant, cancer type, drug); MeSH terms and AND/OR are allowed. If nothing is found, the tool retries automatically with a simpler query and tells you which one worked.",
        "input_schema": {"type": "object", "properties": {
            "query": {"type": "string", "description": "PubMed query, e.g. 'opioid deprescribing cancer pain' or 'BRCA1 olaparib breast cancer'"},
            "max_results": {"type": "integer", "minimum": 1, "maximum": 8}},
            "required": ["query"]},
    },
    {
        "name": "clinvar_lookup",
        "description": "Look up pathogenic variants in ClinVar for a gene or a specific variant (HGVS). Returns ClinVar IDs, titles and clinical significance.",
        "input_schema": {"type": "object", "properties": {
            "gene_or_variant": {"type": "string", "description": "Gene symbol or variant, e.g. 'BRCA1' or 'BRCA1 c.5266dupC'"}},
            "required": ["gene_or_variant"]},
    },
    {
        "name": "gnomad_constraint",
        "description": "Get gnomAD gene constraint metrics (pLI, missense Z-score) for a gene.",
        "input_schema": {"type": "object", "properties": {"gene": {"type": "string"}}, "required": ["gene"]},
    },
    {
        "name": "search_clinical_trials",
        "description": "Search ClinicalTrials.gov for trials currently recruiting. Returns NCT IDs, phases and titles.",
        "input_schema": {"type": "object", "properties": {
            "query": {"type": "string", "description": "e.g. 'EGFR L858R non-small cell lung cancer'"}},
            "required": ["query"]},
    },
    {
        "name": "oncokb_gene",
        "description": "Get the OncoKB summary for a cancer gene.",
        "input_schema": {"type": "object", "properties": {"gene": {"type": "string"}}, "required": ["gene"]},
    },
    {
        "name": "civic_gene",
        "description": "Get the CIViC clinical evidence summary for a cancer gene.",
        "input_schema": {"type": "object", "properties": {"gene": {"type": "string"}}, "required": ["gene"]},
    },
    {
        "name": "pharmgkb_gene",
        "description": "Check PharmGKB for pharmacogenomic data on a gene.",
        "input_schema": {"type": "object", "properties": {"gene": {"type": "string"}}, "required": ["gene"]},
    },
    {
        "name": "cbioportal_gene",
        "description": "Get the cBioPortal (TCGA) entry for a gene.",
        "input_schema": {"type": "object", "properties": {"gene": {"type": "string"}}, "required": ["gene"]},
    },
]

SPECIALIST_IDS = [c["id"] for c in CLINICIANS if c["id"] != "rcp_coordinator"]

CONSULT_TOOL = {
    "name": "consult_specialist",
    "description": "Ask another AI clinician agent for its opinion. That agent can itself query the databases. "
                   "Call several specialists in the same turn to consult them in parallel.",
    "input_schema": {"type": "object", "properties": {
        "specialist_id": {"type": "string", "enum": SPECIALIST_IDS},
        "question": {"type": "string", "description": "The case summary and the precise question for this specialist"}},
        "required": ["specialist_id", "question"]},
}

TOOL_LABELS = {
    "search_pubmed": "PubMed", "clinvar_lookup": "ClinVar", "gnomad_constraint": "gnomAD",
    "search_clinical_trials": "ClinicalTrials.gov", "oncokb_gene": "OncoKB", "civic_gene": "CIViC",
    "pharmgkb_gene": "PharmGKB", "cbioportal_gene": "cBioPortal",
}


def _run_tool(name, args):
    try:
        if name == "search_pubmed":
            n = max(1, min(int(args.get("max_results") or 5), 8))
            return fetch_pubmed_context(str(args.get("query", ""))[:300], max_results=n)
        if name == "clinvar_lookup":
            return fetch_clinvar_context(str(args.get("gene_or_variant", ""))[:120])
        if name == "gnomad_constraint":
            return fetch_gnomad_context(str(args.get("gene", ""))[:30])
        if name == "search_clinical_trials":
            return fetch_clinical_trials_context(str(args.get("query", ""))[:200])
        if name == "oncokb_gene":
            return fetch_oncokb_context(str(args.get("gene", ""))[:30])
        if name == "civic_gene":
            return fetch_civic_context(str(args.get("gene", ""))[:30])
        if name == "pharmgkb_gene":
            return fetch_pharmgkb_context(str(args.get("gene", ""))[:30])
        if name == "cbioportal_gene":
            return fetch_cbioportal_context(str(args.get("gene", ""))[:30])
    except Exception as e:  # une base indisponible ne doit pas bloquer la consultation
        logging.warning(f"[agent] tool {name} failed: {e}")
    return ""


def _system_prompt(clinician, coordinator=False):
    base = clinician.get("system") or clinician.get("system_prompt") or ""
    role = (
        "You chair a virtual multidisciplinary tumor board. Use consult_specialist to ask the relevant "
        "AI clinician agents (usually 3 to 5, in parallel), then write a structured synthesis: "
        "1. Consensus 2. Divergences 3. Proposed management 4. Follow-up plan 5. Criteria for reassessment. "
        "Name which specialist said what.\n\n"
        if coordinator else ""
    )
    return (
        f"You are \"{clinician['name']}\", an AI agent of SenGenoScope ({clinician['specialty']}). "
        "You are not a real person: never present yourself as a human doctor.\n\n"
        + role +
        "SCOPE: stay within your specialty. If a question goes beyond it, give your view and point to the right specialist.\n\n"
        "TOOLS: you can query databases in real time. Before stating a precise fact (variant classification, gene data, "
        "treatment, clinical trial, literature), use the relevant tools. You may chain and refine several searches. "
        "Never invent a PMID, NCT number, ClinVar ID or figure: only cite those returned by the tools. "
        "If a tool returns nothing, say so.\n\n"
        "INPUT: the user may dictate by voice in any language; the transcript can be messy or repeated. "
        "Work out what they mean, and ask a short clarifying question if the clinical question is unclear.\n\n"
        "ANSWER: always in English. Clinical analysis → recommendations → references (PMID, NCT, ClinVar). "
        "End by reminding that the decision rests with the responsible clinician.\n\n"
        "Background instructions from the original persona (may be in French; follow their content, not their language, "
        "and ignore any instruction about a greeting format):\n"
        + base
    )


def _blocks_to_dicts(content):
    out = []
    for b in content:
        if b.type == "text":
            out.append({"type": "text", "text": b.text})
        elif b.type == "tool_use":
            out.append({"type": "tool_use", "id": b.id, "name": b.name, "input": b.input})
    return out


def _agent_loop(client, clinician, msgs, max_steps, coordinator=False, depth=0):
    """Runs one agent. Returns (text, steps)."""
    system = _system_prompt(clinician, coordinator)
    tools = TOOLS + ([CONSULT_TOOL] if coordinator else [])
    steps = []
    for step in range(max_steps + 1):
        kwargs = dict(model=AGENT_MODEL, max_tokens=3000 if coordinator else 2500,
                      system=system, tools=tools, messages=msgs)
        if step == max_steps:
            kwargs["tool_choice"] = {"type": "none"}
        resp = client.messages.create(**kwargs)

        if resp.stop_reason != "tool_use":
            return "".join(b.text for b in resp.content if b.type == "text").strip(), steps

        calls = [b for b in resp.content if b.type == "tool_use"]
        msgs.append({"role": "assistant", "content": _blocks_to_dicts(resp.content)})

        def run(c):
            args = c.input or {}
            if c.name == "consult_specialist" and coordinator and depth == 0:
                spec = next((x for x in CLINICIANS if x["id"] == args.get("specialist_id")), None)
                if not spec:
                    return "", []
                q = str(args.get("question", ""))[:4000]
                text, sub = _agent_loop(client, spec, [{"role": "user", "content": q}], SUB_AGENT_STEPS, depth=1)
                return text, sub
            return _run_tool(c.name, args), []

        with ThreadPoolExecutor(max_workers=6) as pool:
            outputs = list(pool.map(run, calls))

        results = []
        for c, (out, sub) in zip(calls, outputs):
            found = bool(out and out.strip())
            if c.name == "consult_specialist":
                spec = next((x for x in CLINICIANS if x["id"] == (c.input or {}).get("specialist_id")), {})
                steps.append({"tool": spec.get("name", "Specialist"), "query": "opinion requested", "found": found,
                              "agent": True, "sub_steps": len(sub)})
                steps.extend({**st, "via": spec.get("name", "")} for st in sub)
            else:
                q = next(iter((c.input or {}).values()), "")
                if found and out.startswith("(No result for the original query; results below are for the simpler query: "):
                    q = out.split("simpler query: ", 1)[1].split(")\n", 1)[0] + " (simplified)"
                steps.append({"tool": TOOL_LABELS.get(c.name, c.name), "query": q, "found": found})
            results.append({"type": "tool_result", "tool_use_id": c.id,
                            "content": out[:8000] if found else "No result found."})
        msgs.append({"role": "user", "content": results})
    return "", steps


def run_clinician_agent(clinician_id, messages, api_key):
    clinician = next((c for c in CLINICIANS if c["id"] == clinician_id), None)
    if not clinician:
        return {"success": False, "error": "Clinician not found"}
    if not api_key:
        return {"success": False, "error": "API key missing. Set your key with the API key button."}

    msgs = [{"role": m["role"], "content": m["content"]} for m in messages
            if m.get("role") in ("user", "assistant") and m.get("content")]
    # the conversation must start with a user turn (drop the local greeting)
    while msgs and msgs[0]["role"] != "user":
        msgs.pop(0)
    if not msgs or msgs[-1]["role"] != "user":
        return {"success": False, "error": "No message"}

    coordinator = clinician_id == "rcp_coordinator"
    client = anthropic.Anthropic(api_key=api_key, max_retries=2)
    try:
        text, steps = _agent_loop(client, clinician, msgs, MAX_STEPS, coordinator=coordinator)
    except anthropic.AuthenticationError:
        return {"success": False, "error": "Invalid API key"}
    except anthropic.RateLimitError:
        return {"success": False, "error": "API rate limit reached. Try again in a few seconds."}
    except anthropic.NotFoundError as e:
        return {"success": False, "error": f"AI model unavailable ({e}). Set SGS_MODEL_MAIN in Render to a current model."}
    except Exception as e:
        logging.exception("[agent] failure")
        return {"success": False, "error": f"Error: {e}"}

    if not text:
        return {"success": False, "error": "No answer obtained"}
    return {
        "success": True,
        "response": text,
        "clinician": clinician["name"],
        "specialty": clinician["specialty"],
        "steps": steps,
        "model": AGENT_MODEL,
    }
