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

AGENT_MODEL = os.environ.get("SGS_AGENT_MODEL", "claude-sonnet-4-5")
MAX_STEPS = int(os.environ.get("SGS_AGENT_MAX_STEPS", "5"))

TOOLS = [
    {
        "name": "search_pubmed",
        "description": "Search PubMed for recent scientific articles. Returns PMIDs, years, titles and short abstracts. Use precise English keywords (gene, variant, cancer type, drug).",
        "input_schema": {"type": "object", "properties": {
            "query": {"type": "string", "description": "PubMed query, e.g. 'BRCA1 PARP inhibitor triple negative breast cancer'"},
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
        logging.warning(f"[agent] outil {name} en échec: {e}")
    return ""


def _system_prompt(clinician):
    base = clinician.get("system") or clinician.get("system_prompt") or ""
    return (
        f"Tu es « {clinician['name']} », un assistant IA de SenGenoScope ({clinician['specialty']}). "
        "Tu n'es pas une personne réelle : ne te présente jamais comme un médecin humain.\n\n"
        "RESTRICTION DE DOMAINE : reste dans ta spécialité. Si la question en sort, donne ton éclairage "
        "puis oriente vers le spécialiste approprié.\n\n"
        "OUTILS : tu peux interroger des bases de données en temps réel. Avant d'affirmer un fait précis "
        "(classification d'un variant, données d'un gène, traitement, essai clinique, littérature), utilise "
        "les outils pertinents. Tu peux enchaîner plusieurs recherches et les affiner. N'invente jamais de PMID, "
        "de numéro NCT, d'identifiant ClinVar ni de chiffre : cite uniquement ceux renvoyés par les outils. "
        "Si un outil ne renvoie rien, dis-le simplement.\n\n"
        "RÉPONSE : analyse clinique → recommandations → références (PMID, NCT, ClinVar). "
        "Termine en rappelant que la décision revient au clinicien responsable.\n\n"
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


def run_clinician_agent(clinician_id, messages, api_key):
    clinician = next((c for c in CLINICIANS if c["id"] == clinician_id), None)
    if not clinician:
        return {"success": False, "error": "Clinicien non trouvé"}
    if not api_key:
        return {"success": False, "error": "Clé API manquante. Configurez votre clé via le bouton Clé API."}

    msgs = [{"role": m["role"], "content": m["content"]} for m in messages
            if m.get("role") in ("user", "assistant") and m.get("content")]
    if not msgs or msgs[-1]["role"] != "user":
        return {"success": False, "error": "Aucun message"}

    client = anthropic.Anthropic(api_key=api_key)
    system = _system_prompt(clinician)
    steps = []

    try:
        for step in range(MAX_STEPS + 1):
            last = step == MAX_STEPS
            kwargs = dict(model=AGENT_MODEL, max_tokens=2500, system=system, tools=TOOLS, messages=msgs)
            if last:
                kwargs["tool_choice"] = {"type": "none"}
            resp = client.messages.create(**kwargs)

            if resp.stop_reason != "tool_use":
                text = "".join(b.text for b in resp.content if b.type == "text").strip()
                return {
                    "success": True,
                    "response": text or "Aucune réponse",
                    "clinician": clinician["name"],
                    "specialty": clinician["specialty"],
                    "steps": steps,
                    "model": AGENT_MODEL,
                }

            calls = [b for b in resp.content if b.type == "tool_use"]
            msgs.append({"role": "assistant", "content": _blocks_to_dicts(resp.content)})
            with ThreadPoolExecutor(max_workers=4) as pool:
                outputs = list(pool.map(lambda c: _run_tool(c.name, c.input or {}), calls))
            results = []
            for c, out in zip(calls, outputs):
                found = bool(out and out.strip())
                steps.append({
                    "tool": TOOL_LABELS.get(c.name, c.name),
                    "query": next(iter((c.input or {}).values()), ""),
                    "found": found,
                })
                results.append({"type": "tool_result", "tool_use_id": c.id,
                                "content": out[:6000] if found else "No result found."})
            msgs.append({"role": "user", "content": results})
    except anthropic.AuthenticationError:
        return {"success": False, "error": "Clé API invalide"}
    except anthropic.RateLimitError:
        return {"success": False, "error": "Limite API atteinte. Réessayez dans quelques secondes."}
    except Exception as e:
        logging.exception("[agent] échec")
        return {"success": False, "error": f"Erreur: {e}"}

    return {"success": False, "error": "Aucune réponse obtenue"}
