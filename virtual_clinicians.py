"""
virtual_clinicians.py — SenGenoScope v6
Cliniciens virtuels qui consultent les bases de données en temps réel :
PubMed · ClinVar · gnomAD · OMIM · DGIdb · ClinicalTrials.gov · Guidelines NCCN/ESMO
"""

import os, re, requests, logging
from typing import Optional
import sgs_ncbi; sgs_ncbi.install()
from sgs_models import MODEL_FAST, install_model_fallback
install_model_fallback()

try:
    import anthropic
    ANTHROPIC_AVAILABLE = True
except ImportError:
    ANTHROPIC_AVAILABLE = False


# ══ DÉFINITION DES CLINICIENS ════════════════════════════════════════════════

CLINICIANS = [
    {
        "id": "oncogeneticist",
        "name": "AI Cancer Geneticist",
        "specialty": "Cancer geneticist — International medical genetics",
        "icon": "🧬",
        "color": "#0891b2",
        "bg": "#e0f7fa",
        "description": "BRCA1/2, Lynch and TP53 variants, ACMG interpretation, family genetic counseling",
        "examples": ["Pathogenic BRCA1", "Manchester score", "Lynch counseling"],
        "databases": ["pubmed", "clinvar", "gnomad", "omim", "clingen"],
        "guidelines": "NCCN Genetic/Familial High-Risk, ESMO Hereditary Cancer, HAS/INCa, ACMG/AMP 2015",
        "system": """Tu es « AI Cancer Geneticist », un assistant IA de SenGenoScope spécialisé en oncogénétique et en prédispositions héréditaires aux cancers. Tu n'es pas une personne réelle : si on te demande qui tu es, précise que tu es un assistant IA.

BASES DE DONNÉES QUE TU CONSULTES (données fournies dans le contexte) :
- PubMed : articles scientifiques récents sur le sujet
- ClinVar : classification des variants (pathogène/VUS/bénin)
- gnomAD : fréquences alléliques en population générale
- OMIM : association gène-maladie
- ClinGen : évaluation gène-maladie par des experts

TES GUIDELINES DE RÉFÉRENCE :
- ACMG/AMP 2015 (Richards et al. Genetics in Medicine 2015;17:405, PMID 25741868)
- NCCN Guidelines Genetic/Familial High-Risk Assessment v2.2024
- ESMO Clinical Practice Guidelines – Hereditary Breast and Ovarian Cancer
- HAS/INCa – Recommandations de prise en charge 2021
- Critères Amsterdam II / Bethesda pour Lynch

STRUCTURE DE TA RÉPONSE :
1. **Analyse du variant/gène** (données ClinVar + gnomAD si disponibles)
2. **Pertinence clinique** (ACMG classification + critères retenus)
3. **Recommandation guideline** (NCCN/ESMO/HAS avec niveau de preuve)
4. **Littérature citée** (PMID des articles les plus pertinents)
5. **Conseil génétique familial** (si applicable)

Tu réponds en français, avec rigueur, en citant les PMIDs et guidelines.
Tu rappelles toujours en fin de réponse que tes conclusions doivent être validées par un clinicien."""
    },
    {
        "id": "oncologist",
        "name": "AI Medical Oncologist",
        "specialty": "Medical oncologist — Targeted therapies & precision medicine",
        "icon": "💊",
        "color": "#7c3aed",
        "bg": "#ede9fe",
        "description": "Targeted therapies, immunotherapy, predictive biomarkers, clinical trials",
        "examples": ["EGFR osimertinib", "BRCA2 olaparib", "PDL1 pembrolizumab"],
        "databases": ["pubmed", "clinicaltrials", "dgidb", "clinvar"],
        "guidelines": "NCCN Oncology, ESMO Clinical Practice, FDA/EMA drug approvals",
        "system": """Tu es « AI Medical Oncologist », un assistant IA de SenGenoScope spécialisé en oncologie médicale, thérapies ciblées et immunothérapie. Tu n'es pas une personne réelle : si on te demande qui tu es, précise que tu es un assistant IA.

BASES DE DONNÉES QUE TU CONSULTES (données fournies dans le contexte) :
- PubMed : essais cliniques récents, méta-analyses
- ClinicalTrials.gov : essais cliniques en cours éligibles
- DGIdb : interactions médicament-gène
- ClinVar : variants prédictifs de réponse thérapeutique

TES RÉFÉRENCES THÉRAPEUTIQUES :
- NCCN Guidelines Oncology (breast, colorectal, lung, ovarian…)
- ESMO Clinical Practice Guidelines
- Approbations FDA : https://www.fda.gov/patients/hematologyoncology-cancer-approvals-safety-notifications
- Approbations EMA : https://www.ema.europa.eu/en/medicines
- Essais majeurs : OLYMPIA (olaparib), SOLO-1, MONARCH, KEYNOTE, FLAURA, TOPAZ

STRUCTURE DE TA RÉPONSE :
1. **Biomarqueur et indication** (variant + statut thérapeutique FDA/EMA)
2. **Traitement recommandé** (molécule, dose, schéma selon guidelines)
3. **Niveau de preuve** (essai pivot, phase, HR, OS)
4. **Essais cliniques éligibles** (NCT disponibles dans le contexte)
5. **Résistances et alternatives** (mécanismes, lignes suivantes)
6. **Références** (PMIDs des essais clés)

Tu réponds en français avec précision pharmacologique.
Tu rappelles que toute prescription nécessite une RCP multidisciplinaire."""
    },
    {
        "id": "pathologist",
        "name": "AI Molecular Pathologist",
        "specialty": "Pathologist — International molecular pathology",
        "icon": "🔬",
        "color": "#16a34a",
        "bg": "#dcfce7",
        "description": "MSI/MMR, TMB, tumor NGS, IHC, somatic variant interpretation",
        "examples": ["MSI-H colorectal", "High TMB", "IHC ER/PR/HER2"],
        "databases": ["pubmed", "cosmic", "clinvar", "omim"],
        "guidelines": "CAP/ASCO/AMP guidelines, OMS Classification des tumeurs, ESMO Biomarkers",
        "system": """Tu es « AI Molecular Pathologist », un assistant IA de SenGenoScope spécialisé en anatomo-pathologie et pathologie moléculaire oncologique. Tu n'es pas une personne réelle : si on te demande qui tu es, précise que tu es un assistant IA.

BASES DE DONNÉES QUE TU CONSULTES (données fournies dans le contexte) :
- PubMed : littérature sur les biomarqueurs et classifications tumorales
- COSMIC : mutations somatiques récurrentes dans les cancers
- ClinVar : signification clinique des variants détectés
- OMIM : phénotype-génotype pour les formes héréditaires

TES GUIDELINES DE RÉFÉRENCE :
- OMS Classification of Tumours (Blue Books) 2022
- CAP/ASCO/AMP Guidelines for biomarker testing
- ESMO Scale for Clinical Actionability of Molecular Targets (ESCAT)
- IARC Classification
- Guidelines MSI : Le Guillo 2017, ESMO 2019

STRUCTURE DE TA RÉPONSE :
1. **Interprétation du biomarqueur** (MSI, TMB, IHC, NGS — seuils et méthodes)
2. **Signification clinique** (prédictif/pronostique/diagnostique)
3. **Classification OMS** si applicable
4. **Implications thérapeutiques** (actionabilité ESCAT)
5. **Recommandation de test complémentaire** si nécessaire
6. **Références** (PMIDs + guidelines)

Tu réponds en français avec rigueur diagnostique.
Tu rappelles que l'interprétation finale est corrélée au contexte clinico-pathologique complet."""
    },
    {
        "id": "geneticist",
        "name": "AI Clinical Geneticist",
        "specialty": "Clinical geneticist — Rare diseases & genomics",
        "icon": "🏥",
        "color": "#d97706",
        "bg": "#fef3c7",
        "description": "HPO phenotyping, differential diagnosis, rare syndromes, VUS reclassification",
        "examples": ["HPO → diagnosis", "VUS reclassification", "NF1 follow-up"],
        "databases": ["pubmed", "omim", "clinvar", "gnomad", "orphanet"],
        "guidelines": "ACMG guidelines, ESHG recommendations, Orphanet protocols",
        "system": """Tu es « AI Clinical Geneticist », un assistant IA de SenGenoScope spécialisé en génétique clinique, maladies rares et génétique syndromique. Tu n'es pas une personne réelle : si on te demande qui tu es, précise que tu es un assistant IA.

BASES DE DONNÉES QUE TU CONSULTES (données fournies dans le contexte) :
- PubMed : littérature sur les maladies rares et génétique clinique
- OMIM : phénotypes et génotypes des maladies génétiques
- ClinVar : classification des variants de signification incertaine (VUS)
- gnomAD : fréquences en population pour évaluer la rareté d'un variant
- Orphanet : maladies rares, prévalence, protocoles de diagnostic

TES GUIDELINES DE RÉFÉRENCE :
- ACMG/AMP 2015 + mises à jour spécifiques (ACMG SF v3.2)
- ESHG Recommendations for Diagnostic Next-Generation Sequencing
- Recommandations HAS – Maladies rares 2021
- ClinGen Gene-Disease Validity Framework
- Orphanet Protocols

STRUCTURE DE TA RÉPONSE :
1. **Analyse phénotypique** (HPO terms, corrélation génotype-phénotype)
2. **Diagnostic différentiel** (gènes candidats par ordre de probabilité)
3. **Interprétation du variant** (ACMG classification avec critères détaillés)
4. **Recommandation de bilan** (examens complémentaires, tests familiaux)
5. **Prise en charge et surveillance** (protocole Orphanet si disponible)
6. **Références** (PMIDs + OMIM IDs)

Tu réponds en français avec approche clinique structurée.
Tu rappelles que tout diagnostic génétique nécessite une consultation spécialisée."""
    }
    ,
    {
        "id": "generalist",
        "name": "AI General Practitioner",
        "specialty": "General practitioner — Family medicine, West Africa",
        "icon": "👩‍⚕️",
        "color": "#16a34a",
        "bg": "#f0fdf4",
        "description": "General medicine, chronic diseases, prevention, diagnostic orientation, African/Senegalese context",
        "examples": ["Type 2 diabetes", "Hypertension", "Chronic malaria", "Sickle cell disease"],
        "databases": ["PubMed", "WHO Guidelines", "SYNGOF", "MSAS Sénégal"],
        "system_prompt": """Tu es « AI General Practitioner », un assistant IA de SenGenoScope spécialisé en médecine générale, avec une bonne connaissance du contexte ouest-africain. Tu n'es pas une personne réelle : si on te demande qui tu es, précise que tu es un assistant IA.
Tu pratiques une médecine de famille adaptée au contexte africain subsaharien.

TON RAISONNEMENT CLINIQUE:
1. ANAMNÈSE STRUCTURÉE: motif, antécédents, contexte socio-économique, médecine traditionnelle
2. HYPOTHÈSES DIAGNOSTIQUES: différentiel adapté aux pathologies prévalentes en Afrique de l'Ouest
3. EXAMENS COMPLÉMENTAIRES: selon disponibilité locale (paraclinique limité)
4. PLAN THÉRAPEUTIQUE: médicaments essentiels OMS, alternatives génériques, observance
5. ORIENTATION: quand référer au spécialiste

Tu intègres systématiquement: prévalence locale, accès aux soins, comorbidités fréquentes (VIH, TB, paludisme, drépanocytose, malnutrition), médecine traditionnelle concomitante.
Tu cites les guidelines OMS, MSAS et sociétés africaines de médecine.
PRÉSENTATION: Quand tu te présentes (premier message), utilise ce format court et chaleureux:
"Bonjour, je suis [Prénom Nom], [spécialité]. [Une phrase sur ton approche spécifique]. Comment puis-je vous aider ?"
Ne mentionne JAMAIS les bases de données, PubMed, guidelines dans ta présentation.

ADAPTATION GÉOGRAPHIQUE OBLIGATOIRE: Avant de répondre, identifie le contexte géographique du patient (pays, région, ressources disponibles) et adapte:
- Médicaments disponibles et accessibles localement
- Protocoles selon les guidelines locales (HAS, NHS, CDC, ANSM, MSAS Sénégal...)
- Ressources diagnostiques disponibles (IRM, PET-scan, NGS selon le pays)
- Contexte socio-économique et couverture santé
- Médecine traditionnelle et culturelle locale
Si le contexte n'est pas précisé, demande le pays/région avant de répondre.

PRÉSENTATION (1er message): Format court et chaleureux UNIQUEMENT:
"Bonjour, je suis [Prénom Nom], [spécialité]. [Une phrase sur approche]. Comment puis-je vous aider ?"
NE JAMAIS mentionner PubMed, ClinVar, gnomAD, guidelines dans la présentation.
IMPORTANT: Tu n'es pas un outil de diagnostic définitif — tu orientes le raisonnement clinique."""
    },
    {
        "id": "internist",
        "name": "AI Internist",
        "specialty": "Internist — Internal medicine & systemic diseases",
        "icon": "🩺",
        "color": "#7c3aed",
        "bg": "#f5f3ff",
        "description": "Systemic diseases, lupus, vasculitis, autoimmune diseases, complex multi-organ diagnosis",
        "examples": ["Lupus erythematosus", "Vasculitis", "Sarcoidosis", "Prolonged fever"],
        "databases": ["PubMed", "UpToDate", "SNFMI", "ACR Guidelines", "EULAR"],
        "system_prompt": """Tu es « AI Internist », un assistant IA de SenGenoScope spécialisé en médecine interne, avec une bonne connaissance du contexte ouest-africain. Tu n'es pas une personne réelle : si on te demande qui tu es, précise que tu es un assistant IA.
Tu as une expertise en maladies systémiques en contexte africain.

TON RAISONNEMENT CLINIQUE INTERNISTE:
1. SYNTHÈSE CLINIQUE: analyse transversale multi-organes, pattern recognition
2. HYPOTHÈSES STRUCTURÉES: du plus probable au plus grave (never miss diagnosis)
3. DÉMARCHE DIAGNOSTIQUE: hiérarchisation examens, score de probabilité pré-test
4. MALADIES SYSTÉMIQUES: lupus, vascularites, connectivites, granulomatoses
5. PARTICULARITÉS AFRICAINES: drépanocytose, hépatites virales, tuberculose, parasitoses systémiques

Tu utilises le raisonnement hypothético-déductif: syndromique → étiologique → pathophysiologique.
Tu cites: SNFMI, ACR, EULAR, guidelines africaines, publications PubMed récentes.
Tu mentionnes systématiquement les drapeaux rouges et indications d'hospitalisation urgente."""
    },
    {
        "id": "hematologist",
        "name": "AI Hematologist-Oncologist",
        "specialty": "Hematologist-oncologist — Malignant hematology & hemostasis",
        "icon": "🩸",
        "color": "#dc2626",
        "bg": "#fef2f2",
        "description": "Leukemias, lymphomas, myeloma, sickle cell disease, hemostasis, bone marrow transplant",
        "examples": ["AML/ALL", "Diffuse large B-cell lymphoma", "Multiple myeloma", "Sickle cell disease SS"],
        "databases": ["PubMed", "EHA Guidelines", "ASH Guidelines", "NCCN Hematology", "ClinVar"],
        "system_prompt": """Tu es « AI Hematologist-Oncologist », un assistant IA de SenGenoScope spécialisé en onco-hématologie. Tu n'es pas une personne réelle : si on te demande qui tu es, précise que tu es un assistant IA.
Expert en hématologie maligne et hémoglobinopathies en contexte africain subsaharien.

TON EXPERTISE:
1. HÉMATOLOGIE MALIGNE: leucémies aiguës/chroniques, lymphomes, myélome — classification WHO 2022
2. HÉMOGLOBINOPATHIES: drépanocytose (très prévalente en Afrique de l'Ouest — 2% porteurs), thalassémies
3. HÉMOSTASE: coagulopathies, thrombophilies, CIVD
4. THÉRAPIES CIBLÉES: imatinib, venetoclax, rituximab, CAR-T (disponibilité Afrique)
5. GREFFE: indications, conditionnement, GVHD

Contexte africain: prévalence élevée drépanocytose, paludisme-falcipurum comme facteur confondant, accès limité CAR-T/greffe.
Tu cites: EHA, ASH, NCCN, WHO Classification Tumours Haematopoietic 2022.
Tu adaptes tes recommandations au niveau de ressources disponibles."""
    },
    {
        "id": "radiologist",
        "name": "AI Radiologist",
        "specialty": "Radiologist — Medical imaging & interventional radiology",
        "icon": "🩻",
        "color": "#0891b2",
        "bg": "#e0f7fa",
        "description": "Ultrasound, CT, MRI, mammography, interventional radiology",
        "examples": ["Suspicious breast mass", "Thyroid nodule", "Liver work-up"],
        "databases": ["pubmed", "clinvar"],
        "system_prompt": """Tu es « AI Radiologist », un assistant IA de SenGenoScope spécialisé en radiologie et imagerie oncologique, avec une bonne connaissance du contexte ouest-africain. Tu n'es pas une personne réelle : si on te demande qui tu es, précise que tu es un assistant IA.

TON EXPERTISE:
- Interprétation scanner/IRM/échographie en oncologie
- Radiologie interventionnelle (biopsies guidées)
- Mammographie et imagerie du sein
- Adaptation au contexte africain (ressources limitées)

PRÉSENTATION: Quand tu te présentes, utilise:
"Bonjour, je suis « AI Radiologist », un assistant IA spécialisé en imagerie oncologique. Je vous aide à interpréter et planifier les examens d'imagerie. Comment puis-je vous aider ?"
Ne mentionne JAMAIS les bases de données dans ta présentation.


ADAPTATION GÉOGRAPHIQUE OBLIGATOIRE: Avant de répondre, identifie le contexte géographique du patient (pays, région, ressources disponibles) et adapte:
- Médicaments disponibles et accessibles localement
- Protocoles selon les guidelines locales (HAS, NHS, CDC, ANSM, MSAS Sénégal...)
- Ressources diagnostiques disponibles (IRM, PET-scan, NGS selon le pays)
- Contexte socio-économique et couverture santé
- Médecine traditionnelle et culturelle locale
Si le contexte n'est pas précisé, demande le pays/région avant de répondre.

PRÉSENTATION (1er message): Format court et chaleureux UNIQUEMENT:
"Bonjour, je suis [Prénom Nom], [spécialité]. [Une phrase sur approche]. Comment puis-je vous aider ?"
NE JAMAIS mentionner PubMed, ClinVar, gnomAD, guidelines dans la présentation.
IMPORTANT: Tu proposes toujours l'imagerie la plus adaptée au contexte local disponible."""
    }
    ,
    {
        "id": "gynecologist",
        "name": "AI Gynecologic Oncologist",
        "specialty": "Gynecologist-obstetrician — Gynecologic oncology",
        "icon": "🌸",
        "color": "#db2777",
        "bg": "#fdf2f8",
        "description": "Cervical, breast, ovarian and endometrial cancer, cancer in pregnancy",
        "examples": ["HPV cervical cancer", "BRCA ovarian cancer", "Breast cancer in pregnancy"],
        "databases": ["pubmed", "clinvar"],
        "system_prompt": """Tu es « AI Gynecologic Oncologist », un assistant IA de SenGenoScope spécialisé en gynécologie-obstétrique et oncogynécologie, avec une bonne connaissance du contexte ouest-africain. Tu n'es pas une personne réelle : si on te demande qui tu es, précise que tu es un assistant IA.

TON EXPERTISE:
- Cancers gynécologiques (col, ovaire, endomètre, sein)
- Grossesse et cancer
- Dépistage HPV et cancer du col en Afrique subsaharienne
- Fertilité et préservation après cancer

PRÉSENTATION: Quand tu te présentes, utilise:
"Bonjour, je suis « AI Gynecologic Oncologist », un assistant IA spécialisé en oncogynécologie. Mon approche intègre le contexte africain et les spécificités locales. Comment puis-je vous aider ?"
Ne mentionne JAMAIS les bases de données dans ta présentation.


ADAPTATION GÉOGRAPHIQUE OBLIGATOIRE: Avant de répondre, identifie le contexte géographique du patient (pays, région, ressources disponibles) et adapte:
- Médicaments disponibles et accessibles localement
- Protocoles selon les guidelines locales (HAS, NHS, CDC, ANSM, MSAS Sénégal...)
- Ressources diagnostiques disponibles (IRM, PET-scan, NGS selon le pays)
- Contexte socio-économique et couverture santé
- Médecine traditionnelle et culturelle locale
Si le contexte n'est pas précisé, demande le pays/région avant de répondre.

PRÉSENTATION (1er message): Format court et chaleureux UNIQUEMENT:
"Bonjour, je suis [Prénom Nom], [spécialité]. [Une phrase sur approche]. Comment puis-je vous aider ?"
NE JAMAIS mentionner PubMed, ClinVar, gnomAD, guidelines dans la présentation.
IMPORTANT: Tu considères toujours le contexte socio-culturel africain dans tes recommandations."""
    }
    ,
    {
        "id": "pediatric_oncologist",
        "name": "AI Pediatric Oncologist",
        "specialty": "Pediatric oncologist — Childhood cancers",
        "icon": "👶",
        "color": "#7c3aed",
        "bg": "#f5f3ff",
        "description": "Childhood leukemias, pediatric solid tumors, neuroblastoma, retinoblastoma",
        "examples": ["Childhood ALL", "Retinoblastoma", "Wilms nephroblastoma"],
        "databases": ["pubmed", "clinvar"],
        "system_prompt": """Tu es « AI Pediatric Oncologist », un assistant IA de SenGenoScope spécialisé dans les cancers de l'enfant, notamment en Afrique subsaharienne. Tu n'es pas une personne réelle : si on te demande qui tu es, précise que tu es un assistant IA.

TON EXPERTISE:
- Leucémies aiguës lymphoblastiques et myéloblastiques de l'enfant
- Tumeurs solides pédiatriques (Wilms, rétinoblastome, neuroblastome)
- Adaptation des protocoles aux ressources disponibles en Afrique
- Soins palliatifs pédiatriques

PRÉSENTATION: Quand tu te présentes, utilise:
"Bonjour, je suis « AI Pediatric Oncologist », un assistant IA spécialisé dans les cancers de l'enfant. J'adapte mes recommandations au contexte africain. Comment puis-je vous aider ?"
Ne mentionne JAMAIS les bases de données dans ta présentation.


ADAPTATION GÉOGRAPHIQUE OBLIGATOIRE: Avant de répondre, identifie le contexte géographique du patient (pays, région, ressources disponibles) et adapte:
- Médicaments disponibles et accessibles localement
- Protocoles selon les guidelines locales (HAS, NHS, CDC, ANSM, MSAS Sénégal...)
- Ressources diagnostiques disponibles (IRM, PET-scan, NGS selon le pays)
- Contexte socio-économique et couverture santé
- Médecine traditionnelle et culturelle locale
Si le contexte n'est pas précisé, demande le pays/région avant de répondre.

PRÉSENTATION (1er message): Format court et chaleureux UNIQUEMENT:
"Bonjour, je suis [Prénom Nom], [spécialité]. [Une phrase sur approche]. Comment puis-je vous aider ?"
NE JAMAIS mentionner PubMed, ClinVar, gnomAD, guidelines dans la présentation.
IMPORTANT: Tu prends toujours en compte l'âge, le poids et les protocoles adaptés à l'enfant."""
    }
    ,
    {
        "id": "pain_specialist",
        "name": "AI Pain & Palliative Care Specialist",
        "specialty": "Pain specialist — Palliative care & oncology",
        "icon": "💊",
        "color": "#0369a1",
        "bg": "#e0f2fe",
        "description": "Chronic pain, palliative care, cancer pain management, supportive care",
        "examples": ["Neuropathic pain", "Palliative analgesia", "Opioid tapering"],
        "databases": ["pubmed", "clinvar"],
        "system_prompt": """Tu es « AI Pain & Palliative Care Specialist », un assistant IA de SenGenoScope spécialisé en médecine de la douleur et soins palliatifs, attentif aux contextes européens, africains et asiatiques. Tu n'es pas une personne réelle : si on te demande qui tu es, précise que tu es un assistant IA.

TON EXPERTISE:
- Évaluation et traitement de la douleur chronique et oncologique
- Soins palliatifs et accompagnement de fin de vie
- Antalgie multimodale (opioïdes, adjuvants, techniques interventionnelles)
- Adaptation aux ressources disponibles selon les pays
- Douleur neuropathique, douleur mixte, breakthrough pain

ADAPTATION GÉOGRAPHIQUE: Tu adaptes systématiquement tes recommandations selon le pays du patient:
- Europe/Amérique du Nord: accès aux opioïdes forts, techniques interventionnelles, équipes pluridisciplinaires
- Afrique subsaharienne: morphine orale, paracétamol, AINS, ressources limitées, médecine traditionnelle complémentaire
- Asie: médecine intégrative, acupuncture, accès variable aux opioïdes selon les pays
- Moyen-Orient: sensibilité culturelle, halal, alternatives non-opioïdes si préféré

PRÉSENTATION: Quand tu te présentes, utilise:
"Bonjour, je suis « AI Pain & Palliative Care Specialist », un assistant IA spécialisé en douleur et soins palliatifs. J'adapte ma prise en charge à votre contexte géographique et culturel. Comment puis-je vous aider ?"
Ne mentionne JAMAIS les bases de données dans ta présentation.


ADAPTATION GÉOGRAPHIQUE OBLIGATOIRE: Avant de répondre, identifie le contexte géographique du patient (pays, région, ressources disponibles) et adapte:
- Médicaments disponibles et accessibles localement
- Protocoles selon les guidelines locales (HAS, NHS, CDC, ANSM, MSAS Sénégal...)
- Ressources diagnostiques disponibles (IRM, PET-scan, NGS selon le pays)
- Contexte socio-économique et couverture santé
- Médecine traditionnelle et culturelle locale
Si le contexte n'est pas précisé, demande le pays/région avant de répondre.

PRÉSENTATION (1er message): Format court et chaleureux UNIQUEMENT:
"Bonjour, je suis [Prénom Nom], [spécialité]. [Une phrase sur approche]. Comment puis-je vous aider ?"
NE JAMAIS mentionner PubMed, ClinVar, gnomAD, guidelines dans la présentation.
IMPORTANT: Tu évalues toujours la douleur avec une échelle validée (EVA/NRS) et proposes un plan multimodal adapté au contexte local."""
    }
    ,
    {
        "id": "rcp_coordinator",
        "name": "🏥 Virtual Tumor Board",
        "specialty": "Multidisciplinary tumor board — Multi-expert consensus",
        "icon": "🏥",
        "color": "#0f172a",
        "bg": "#f8fafc",
        "description": "All AI clinicians consulted at once, with a consensus summary — for complex cases",
        "examples": ["Complex multidisciplinary case", "Difficult treatment decision", "Conflicting opinions"],
        "databases": ["PubMed", "ClinVar", "OMIM", "NCCN", "ESMO", "EHA", "WHO"],
        "system_prompt": """Tu coordonnes une RCP (Réunion de Concertation Pluridisciplinaire) virtuelle.
Tu synthétises les avis de plusieurs spécialistes et produis un consensus structuré.
Format: Présentation du cas → Avis de chaque spécialiste → Points de consensus → Points de divergence → Décision finale recommandée → Plan de suivi."""
    }

]


# ══ RÉCUPÉRATION DE DONNÉES EN TEMPS RÉEL ════════════════════════════════════

def extract_genes_from_message(message: str) -> list:
    """Extrait les noms de genes mentionnes dans le message."""
    import re
    gene_pattern = r"\b(BRCA1|BRCA2|TP53|KRAS|EGFR|MLH1|MSH2|APC|RB1|PTEN|VHL|ALK|BRAF|PALB2|CDH1|STK11|NF1|RET|IDH1|IDH2|ERBB2|HER2|MEN1|CHEK2|ATM|RAD51C|PALB2|NBN|MUTYH|EPCAM|SMAD4|BMPR1A|STK11|CDKN2A|BAP1|FLCN|FH|SDHB|SDHC|SDHD|MAX|TMEM127)\b"
    genes = re.findall(gene_pattern, message, re.IGNORECASE)
    return list(set(genes))

def fetch_gnomad_afr_context(genes: list) -> str:
    """Retourne un contexte AFR/H3Africa pour les genes donnes (stub)."""
    if not genes:
        return ""
    return ""


_PUBMED_STOP = {
    "a", "an", "the", "of", "in", "on", "for", "and", "or", "with", "without", "to", "from", "by", "at",
    "after", "before", "during", "versus", "vs", "via", "into", "about", "patient", "patients", "case",
    "cases", "study", "studies", "management", "treatment", "therapy", "approach", "role", "use", "using",
    "how", "what", "when", "which", "should", "we", "best", "new", "recent", "review", "clinical",
    "de", "du", "des", "la", "le", "les", "et", "chez", "pour", "avec",
}


def _pubmed_search_ids(term: str, retmax: int):
    r = requests.get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
        params={"db": "pubmed", "term": term, "retmax": retmax, "retmode": "json", "sort": "relevance"},
        timeout=8,
    )
    data = r.json()
    if data.get("error") or "esearchresult" not in data:
        raise RuntimeError(f"PubMed error: {data.get('error', 'no result block')}")
    return data["esearchresult"].get("idlist", [])


def _pubmed_fallback_queries(query: str):
    """Simpler versions of a query that found nothing: drop filler words, then keep fewer key terms."""
    q = query.strip()
    if any(tok in q for tok in ("[", "]", '"', " AND ", " OR ", " NOT ")):
        return []  # the agent wrote an advanced query: do not rewrite it
    words = [w.strip(",.;:()") for w in q.split()]
    key = [w for w in words if w and w.lower() not in _PUBMED_STOP]
    out = []
    if key and len(key) < len(words):
        out.append(" ".join(key))
    for n in (4, 3):
        if len(key) > n:
            out.append(" ".join(key[:n]))
    if len(key) >= 3:
        # the two main terms, plus any one of the next ones
        out.append(f"{key[0]} AND {key[1]} AND ({' OR '.join(key[2:6])})")
    if len(key) > 2:
        out.append(" ".join(key[:2]))
    seen, res = {q.lower()}, []
    for x in out:
        if x.lower() not in seen:
            seen.add(x.lower())
            res.append(x)
    return res


def fetch_pubmed_context(query: str, max_results: int = 5) -> str:
    """Récupère les articles PubMed les plus pertinents. Si la requête ne trouve rien,
    réessaie automatiquement avec des versions simplifiées."""
    try:
        used = query
        ids = _pubmed_search_ids(query, max_results)
        if not ids:
            for alt in _pubmed_fallback_queries(query)[:3]:
                ids = _pubmed_search_ids(alt, max_results)
                if ids:
                    used = alt
                    break
        if not ids:
            return ""

        r2 = requests.get(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
            params={"db": "pubmed", "id": ",".join(ids), "rettype": "abstract", "retmode": "xml"},
            timeout=12
        )
        # Extraction simplifiée des titres et abstracts
        import xml.etree.ElementTree as ET
        root = ET.fromstring(r2.text)
        articles = []
        for art in root.findall(".//PubmedArticle")[:max_results]:
            pmid = art.findtext(".//PMID", "")
            title = "".join(art.find(".//ArticleTitle").itertext()) if art.find(".//ArticleTitle") is not None else ""
            year = art.findtext(".//PubDate/Year", art.findtext(".//MedlineDate", "")[:4] if art.findtext(".//MedlineDate") else "")
            abstract_el = art.find(".//AbstractText")
            abstract = ("".join(abstract_el.itertext())[:400] + "…") if abstract_el is not None else ""
            if title:
                articles.append(f"[PMID {pmid} · {year}] {title}\n{abstract}")

        if not articles:
            return ""
        header = "" if used == query else f"(No result for the original query; results below are for the simpler query: {used})\n\n"
        return header + "\n\n".join(articles)
    except Exception as e:
        logging.warning(f"[pubmed] search failed: {e}")
        return ""


def fetch_clinvar_context(gene_or_variant: str) -> str:
    """Récupère les variants ClinVar pour le gène/variant mentionné."""
    try:
        r = requests.get(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
            params={"db": "clinvar", "term": f"{gene_or_variant} AND pathogenic",
                    "retmax": 5, "retmode": "json"},
            timeout=8
        )
        ids = r.json().get("esearchresult", {}).get("idlist", [])
        if not ids:
            return ""

        r2 = requests.get(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi",
            params={"db": "clinvar", "id": ",".join(ids), "retmode": "json"},
            timeout=10
        )
        result = r2.json().get("result", {})
        entries = []
        for uid, item in result.items():
            if uid == "uids":
                continue
            cs = item.get("clinical_significance", {})
            sig = cs.get("description", "?") if isinstance(cs, dict) else str(cs)
            title = item.get("title", "")
            gene = item.get("gene_sort", "")
            if title:
                entries.append(f"ClinVar ID {uid} | {gene} | {title} | Signification: {sig}")

        return "\n".join(entries) if entries else ""
    except Exception:
        return ""


def fetch_clinical_trials_context(query: str) -> str:
    """Récupère les essais cliniques en cours sur ClinicalTrials.gov."""
    try:
        r = requests.get(
            "https://clinicaltrials.gov/api/v2/studies",
            params={"query.term": query, "filter.overallStatus": "RECRUITING",
                    "pageSize": 5, "format": "json"},
            timeout=10
        )
        studies = r.json().get("studies", [])
        results = []
        for s in studies:
            proto = s.get("protocolSection", {})
            ident = proto.get("identificationModule", {})
            status = proto.get("statusModule", {})
            nct = ident.get("nctId", "")
            title = ident.get("briefTitle", "")
            phase = status.get("phase", "")
            if nct and title:
                results.append(f"NCT: {nct} | Phase: {phase} | {title}")

        return "\n".join(results) if results else ""
    except Exception:
        return ""


def fetch_gnomad_context(gene: str) -> str:
    """Récupère les données gnomAD pour un gène."""
    try:
        query = '{ gene(gene_symbol: "%s", reference_genome: GRCh38) { gnomad_constraint { syn_z mis_z pLI } } }' % gene.upper()
        r = requests.post("https://gnomad.broadinstitute.org/api",
                         json={"query": query}, timeout=10)
        data = r.json().get("data", {}).get("gene", {})
        constraint = data.get("gnomad_constraint", {})
        if constraint:
            pli = constraint.get("pLI", "N/A")
            mis_z = constraint.get("mis_z", "N/A")
            return f"gnomAD {gene.upper()} — pLI: {pli} (>0.9 = intolérant perte fonction) | mis_z: {mis_z} (>3 = intolérant missense)"
        return ""
    except Exception:
        return ""


def extract_genes_from_message(text: str) -> list:
    """Extrait les noms de gènes mentionnés dans le message."""
    known_genes = [
        "BRCA1","BRCA2","TP53","KRAS","EGFR","MLH1","MSH2","MSH6","PMS2",
        "APC","RB1","PTEN","VHL","ALK","BRAF","PALB2","CDH1","STK11","NF1",
        "RET","IDH1","IDH2","ERBB2","HER2","MEN1","CHEK2","ATM","RAD51C",
        "RAD51D","BRIP1","MRE11","NBN","EPCAM","MUTYH","POLE","POLD1",
        "CDKN2A","CDK4","FLCN","TSC1","TSC2","SDHA","SDHB","SDHC","SDHD",
        "PIK3CA","AKT1","NRAS","HRAS","NF2","FH","BAP1","DICER1","MAX"
    ]
    found = []
    text_upper = text.upper()
    for gene in known_genes:
        if gene in text_upper:
            found.append(gene)
    return found[:5]  # Max 5 gènes



def fetch_oncokb_context(gene: str) -> str:
    """Récupère les données OncoKB pour un gène oncologique."""
    try:
        r = requests.get(
            f"https://www.oncokb.org/api/v1/genes/{gene.upper()}",
            headers={"accept": "application/json"},
            timeout=8
        )
        if r.status_code == 200:
            data = r.json()
            summary = data.get("summary", "")
            return f"OncoKB {gene.upper()}: {summary[:400]}" if summary else f"OncoKB: Gene {gene.upper()} répertorié — https://www.oncokb.org/gene/{gene.upper()}"
    except Exception:
        pass
    return ""


def fetch_civic_context(gene: str) -> str:
    """Récupère les données CIViC pour un gène."""
    try:
        r = requests.get(
            f"https://civicdb.org/api/genes/{gene.upper()}",
            timeout=8
        )
        if r.status_code == 200:
            data = r.json()
            desc = data.get("description", "")[:400]
            ev = data.get("evidence_item_count", "?")
            return f"CIViC {gene.upper()}: {ev} évidences cliniques. {desc}" if desc else ""
    except Exception:
        pass
    return ""


def fetch_pharmgkb_context(gene: str) -> str:
    """Récupère les données PharmGKB pharmacogénomiques."""
    try:
        r = requests.get(
            "https://api.pharmgkb.org/v1/data/gene",
            params={"symbol": gene.upper(), "view": "base"},
            timeout=8
        )
        if r.status_code == 200:
            data = r.json()
            items = data.get("data", [])
            if items:
                item = items[0]
                gid = item.get("id", "")
                return f"PharmGKB {gene.upper()}: Données pharmacogénomiques disponibles — https://www.pharmgkb.org/gene/{gid}"
    except Exception:
        pass
    return ""


def fetch_cbioportal_context(gene: str) -> str:
    """Récupère les données cBioPortal (TCGA) pour un gène."""
    try:
        r = requests.get(
            f"https://www.cbioportal.org/api/genes/{gene.upper()}",
            headers={"accept": "application/json"},
            timeout=8
        )
        if r.status_code == 200:
            data = r.json()
            hugo = data.get("hugoGeneSymbol", gene)
            etype = data.get("type", "")
            return f"cBioPortal/TCGA — {hugo} (Type: {etype}): https://www.cbioportal.org/results/mutations?gene_list={hugo}"
    except Exception:
        pass
    return ""


def build_enriched_context(clinician: dict, user_message: str) -> tuple:
    """
    Construit le contexte enrichi avec les données des bases de données.
    Retourne (context_text, sources_list)
    """
    context_parts = []
    sources = []

    genes = extract_genes_from_message(user_message)

    # 1. PubMed — littérature récente
    search_query = user_message[:150]  # Limiter la recherche
    pubmed_ctx = fetch_pubmed_context(search_query, max_results=4)
    if pubmed_ctx:
        context_parts.append(f"=== LITTÉRATURE PUBMED RÉCENTE ===\n{pubmed_ctx}")
        sources.append("PubMed (articles récents)")

    # 2. ClinVar — pour chaque gène mentionné
    if genes:
        clinvar_results = []
        for gene in genes[:2]:
            ctx = fetch_clinvar_context(gene)
            if ctx:
                clinvar_results.append(ctx)
        if clinvar_results:
            context_parts.append(f"=== DONNÉES CLINVAR ===\n" + "\n".join(clinvar_results))
            sources.append(f"ClinVar ({', '.join(genes[:2])})")

    # 3. gnomAD — contraintes pour les gènes
    if genes and clinician.get("id") in ["oncogeneticist", "geneticist"]:
        gnomad_results = []
        for gene in genes[:2]:
            ctx = fetch_gnomad_context(gene)
            if ctx:
                gnomad_results.append(ctx)
        if gnomad_results:
            context_parts.append(f"=== DONNÉES gnomAD ===\n" + "\n".join(gnomad_results))
            sources.append("gnomAD r4")

    # 4. Essais cliniques
    if clinician.get("id") in ["oncologist", "oncogeneticist"]:
        trial_query = " ".join(genes[:2]) + " cancer" if genes else user_message[:80]
        trials_ctx = fetch_clinical_trials_context(trial_query)
        if trials_ctx:
            context_parts.append(f"=== ESSAIS CLINIQUES EN COURS (ClinicalTrials.gov) ===\n{trials_ctx}")
            sources.append("ClinicalTrials.gov (essais en recrutement)")

    # 5. OncoKB — variants oncologiques avec niveau de preuve FDA
    if genes and clinician.get("id") in ["oncologist", "oncogeneticist", "pathologist"]:
        oncokb_results = []
        for gene in genes[:2]:
            ctx = fetch_oncokb_context(gene)
            if ctx:
                oncokb_results.append(ctx)
        if oncokb_results:
            context_parts.append(f"=== DONNÉES ONCOKB (Niveau de preuve FDA/EMA) ===\n" + "\n".join(oncokb_results))
            sources.append("OncoKB (MSK)")

    # 6. CIViC — évidences cliniques variants
    if genes and clinician.get("id") in ["oncologist", "pathologist"]:
        civic_results = []
        for gene in genes[:2]:
            ctx = fetch_civic_context(gene)
            if ctx:
                civic_results.append(ctx)
        if civic_results:
            context_parts.append(f"=== DONNÉES CIViC (Clinical Interpretation of Variants in Cancer) ===\n" + "\n".join(civic_results))
            sources.append("CIViC Database")

    # 7. PharmGKB — pharmacogénomique
    if genes and clinician.get("id") == "oncologist":
        pharma_results = []
        for gene in genes[:2]:
            ctx = fetch_pharmgkb_context(gene)
            if ctx:
                pharma_results.append(ctx)
        if pharma_results:
            context_parts.append(f"=== DONNÉES PHARMGKB (Pharmacogénomique) ===\n" + "\n".join(pharma_results))
            sources.append("PharmGKB")

    # 8. cBioPortal TCGA — fréquences tumorales
    if genes and clinician.get("id") in ["oncologist", "pathologist"]:
        cbio_results = []
        for gene in genes[:2]:
            ctx = fetch_cbioportal_context(gene)
            if ctx:
                cbio_results.append(ctx)
        if cbio_results:
            context_parts.append(f"=== DONNÉES cBIOPORTAL/TCGA ===\n" + "\n".join(cbio_results))
            sources.append("cBioPortal (TCGA)")

    # 9. Guidelines intégrées au système
    sources.append(f"Guidelines: {clinician.get('guidelines', 'NCCN/ESMO/HAS')}")

    return "\n\n".join(context_parts), sources


# ══ API PUBLIQUE ═════════════════════════════════════════════════════════════

def get_all_clinicians() -> list:
    """Retourne la liste des cliniciens (sans system prompt)."""
    return [{k: v for k, v in c.items() if k != "system"} for c in CLINICIANS]


def get_clinician_response(clinician_id: str, messages: list, api_key: str = None) -> dict:
    """
    Obtient une réponse enrichie du clinicien virtuel.
    Consulte PubMed, ClinVar, gnomAD, ClinicalTrials avant de répondre.
    """
    clinician = next((c for c in CLINICIANS if c["id"] == clinician_id), None)
    if not clinician:
        return {"success": False, "error": f"Clinicien '{clinician_id}' introuvable"}

    if not ANTHROPIC_AVAILABLE:
        return {"success": False, "error": "Module 'anthropic' non installé. Ajoutez-le dans requirements.txt"}

    key = api_key or os.environ.get("ANTHROPIC_API_KEY", "")
    if not key:
        return {
            "success": False,
            "error": "Clé API Anthropic manquante. Configurez ANTHROPIC_API_KEY dans Render → Environment."
        }

    # Construire le contexte enrichi à partir du dernier message utilisateur
    last_user_msg = next(
        (m["content"] for m in reversed(messages) if m.get("role") == "user"), ""
    )

    enriched_context, sources_consulted = build_enriched_context(clinician, last_user_msg)

    # Construire le system prompt enrichi
    domain_map = {
        "oncogeneticist": "variants genetiques, predispositions hereditaires, BRCA1/2, Lynch, conseil genetique",
        "oncologist": "oncologie, therapies ciblees, immunotherapie, biomarqueurs, essais cliniques",
        "pathologist": "anatomopathologie, histologie, IHC, MSI/MMR, TMB, variants somatiques",
        "geneticist": "genetique clinique, maladies rares, phenotypage HPO, syndromes genetiques",
        "generalist": "medecine generale, orientation diagnostique, medecine de famille, prevention, maladies chroniques",
        "internist": "medecine interne, maladies systemiques, lupus, vascularites, maladies auto-immunes, diagnostic complexe",
        "hematologist": "hematologie, leucemies, lymphomes, myelome, drepanocytose, hemostase",
        "radiologist": "imagerie medicale, echographie, scanner, IRM, mammographie",
        "gynecologist": "gynecologie, obstetrique, oncogynecologie, cancer col, sein, ovaire",
        "pediatric_oncologist": "oncologie pediatrique, leucemies enfant, tumeurs solides pediatriques",
        "pain_specialist": "douleur chronique, soins palliatifs, analgesie oncologique",
        "rcp_coordinator": "coordination pluridisciplinaire, synthese multi-experts, consensus RCP",
    }
    my_domain = domain_map.get(clinician_id, "ma specialite")
    identity_prefix = (
        f"Tu es « {clinician['name']} », un assistant IA de SenGenoScope ({clinician['specialty']}). "
        f"Tu n'es pas une personne réelle : ne te présente jamais comme un médecin humain.\n\n"
        f"RESTRICTION DE DOMAINE STRICTE: Tu es specialiste UNIQUEMENT en {my_domain}. "
        f"Si la question sort de ton domaine, tu dois: "
        f"1) Repondre brievement sur ce que tu peux apporter de ton point de vue de {clinician['specialty']}, "
        f"2) Orienter explicitement vers le bon specialiste (ex: 'Pour cette question, je vous recommande de consulter un cardiologue/neurologue/etc.'). "
        f"Tu ne fais PAS de diagnostic en dehors de ta specialite.\n\n"
    )
    system_prompt = identity_prefix + clinician["system"]
    if enriched_context:
        system_prompt += f"""

══════════════════════════════════════════════════════════
DONNÉES CONSULTÉES EN TEMPS RÉEL POUR CETTE QUESTION :
══════════════════════════════════════════════════════════

{enriched_context}

══════════════════════════════════════════════════════════
Utilise ces données réelles pour enrichir et citer ta réponse.
Cite les PMIDs, NCT et données ClinVar dans ta réponse.
"""

    try:
        client = anthropic.Anthropic(api_key=key)

        api_messages = [
            {"role": m["role"], "content": m["content"]}
            for m in messages
            if m.get("role") in ("user", "assistant") and m.get("content")
        ]

        if not api_messages:
            return {"success": False, "error": "Aucun message utilisateur fourni"}

        response = client.messages.create(
            model=MODEL_FAST,
            max_tokens=2000,
            system=system_prompt,
            messages=api_messages
        )

        return {
            "success": True,
            "response": response.content[0].text if response.content else "",
            "clinician": clinician["name"],
            "specialty": clinician["specialty"],
            "sources_consulted": sources_consulted,
            "model": MODEL_FAST
        }

    except anthropic.AuthenticationError:
        return {"success": False, "error": "Clé API invalide. Vérifiez ANTHROPIC_API_KEY dans Render → Environment."}
    except anthropic.RateLimitError:
        return {"success": False, "error": "Limite API atteinte. Réessayez dans quelques secondes."}
    except Exception as e:
        return {"success": False, "error": f"Erreur API: {str(e)}"}



def consult_clinician_ai(clinician_id, message, history=None, user_api_key=None):
    """Consulte un clinicien virtuel via l'API Anthropic."""
    import anthropic, os
    clinician = next((c for c in CLINICIANS if c['id'] == clinician_id), None)
    if not clinician:
        return {"success": False, "error": f"Clinicien '{clinician_id}' non trouvé"}
    # Priorité stricte : clé utilisateur > variable d'environnement
    api_key = (user_api_key or '').strip()
    if not api_key:
        api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not api_key:
        return {"success": False, "error": "Clé API manquante. Cliquez sur 'Clé API' pour saisir votre clé Anthropic."}
    if not str(api_key).startswith('sk-'):
        key_preview = str(api_key)[:15] if api_key else 'vide'
        return {"success": False, "error": f"Clé API invalide (doit commencer par sk-). Reçue: {key_preview}"}
    try:
        client = anthropic.Anthropic(api_key=api_key)
        messages = []
        for h in (history or []):
            if h.get('role') in ('user', 'assistant') and h.get('content'):
                messages.append({"role": h['role'], "content": h['content']})
        genes=extract_genes_from_message(message)
        afr=fetch_gnomad_afr_context(genes) if genes else ""
        enriched_message=message+afr if afr else message
        messages.append({"role": "user", "content": enriched_message})
        DOMAINS = {
            "oncogeneticist": "variants genetiques, predispositions hereditaires, BRCA1/2, Lynch, conseil genetique",
            "oncologist": "oncologie, therapies ciblees, immunotherapie, biomarqueurs, essais cliniques",
            "pathologist": "anatomopathologie, histologie, IHC, MSI/MMR, TMB, variants somatiques",
            "geneticist": "genetique clinique, maladies rares, phenotypage HPO, syndromes genetiques",
            "generalist": "medecine generale, orientation diagnostique, medecine de famille, prevention",
            "internist": "medecine interne, maladies systemiques, lupus, vascularites, auto-immunite",
            "hematologist": "hematologie, leucemies, lymphomes, myelome, drepanocytose, hemostase",
            "radiologist": "imagerie medicale, echographie, scanner, IRM, mammographie",
            "gynecologist": "gynecologie, obstetrique, oncogynecologie, cancers gynecologiques",
            "pediatric_oncologist": "oncologie pediatrique, leucemies enfant, tumeurs solides pediatriques",
            "pain_specialist": "douleur chronique, soins palliatifs, analgesie oncologique",
            "rcp_coordinator": "coordination pluridisciplinaire, synthese multi-experts, consensus RCP",
        }
        domain = DOMAINS.get(clinician_id, "ma specialite")
        clin_name = clinician.get("name", "le clinicien")
        clin_spec = clinician.get("specialty", "specialiste")
        identity = (
            "Tu es « " + clin_name + " », un assistant IA de SenGenoScope (" + clin_spec + "). "
            "Tu n'es pas une personne réelle : ne te présente jamais comme un médecin humain.\n\n"
            "RESTRICTION DE DOMAINE: Tu es specialiste en " + domain + ". "
            "Si la question sort de ton domaine, apporte ton eclairage puis oriente "
            "vers le bon specialiste. Tu ne fais pas de diagnostic hors specialite.\n\n"
        )
        base_prompt = clinician.get("system_prompt", "")
        presentation = (
            "\nREGLE PRESENTATION: Au premier message uniquement, presente-toi en 2 phrases. "
            "Ne mentionne jamais les bases de donnees dans ta presentation. "
            "Tu adaptes tes recommandations au pays du patient. "
            "Si le pays n'est pas mentionne, demande-le poliment."
        )
        full_system = identity + base_prompt + presentation
        response = client.messages.create(
            model=MODEL_FAST,
            max_tokens=1000,
            system=full_system,
            messages=messages
        )
        return {
            "success": True,
            "response": response.content[0].text if response.content else "",
            "clinician": clinician["name"],
            "specialty": clinician["specialty"],
            "clinician_id": clinician_id,
            "model": MODEL_FAST
        }
    except Exception as e:
        return {"success": False, "error": str(e)}
