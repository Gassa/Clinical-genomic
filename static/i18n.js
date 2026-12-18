/* SenGenoScope — i18n (EN par défaut, FR en option)
   Traduit le texte affiché et les messages générés par le JavaScript.
   Langue mémorisée dans localStorage « sgs_lang » (partagée par toutes les pages). */
(function () {
  'use strict';
  var DICT = {
"SenGenoScope — 🧬 Plateforme d'Oncogénomique Clinique": "SenGenoScope — 🧬 Clinical Oncogenomics Platform",
"CIViC — Variants Cancer": "CIViC — Cancer variants",
"LOVD — Variants héréditaires": "LOVD — Hereditary variants",
"SpliceAI — Épissage": "SpliceAI — Splicing",
"Usage clinique confidentiel": "Confidential clinical use",
"🗂️ Dossiers": "🗂️ Records",
"— Sélectionner —": "— Select —",
"-- Sélectionner --": "-- Select --",
"OMIM — Liens directs": "OMIM — Direct links",
"Contexte Africain — AWI-Gen & H3Africa": "African context — AWI-Gen & H3Africa",
"Les scores PRS standard sont calibrés sur populations européennes (UK Biobank). Pour patients africains/sénégalais, les SNPs et fréquences alléliques diffèrent significativement. AWI-Gen (n=12,000 Africains subsahariens) et H3Africa fournissent des données de référence adaptées.": "Standard PRS scores are calibrated on European populations (UK Biobank). For African/Senegalese patients, SNPs and allele frequencies differ significantly. AWI-Gen (n=12,000 sub-Saharan Africans) and H3Africa provide suitable reference data.",
"⚠️ Interpréter avec précaution — biais de transférabilité PRS documenté (Duncan et al. 2019, Nature Genetics).": "⚠️ Interpret with caution — documented PRS transferability bias (Duncan et al. 2019, Nature Genetics).",
"🤖 Analyse IA": "🤖 AI analysis",
"🤖 Analyse IA de séquence ADN / HGVS": "🤖 AI analysis of DNA sequence / HGVS",
"Collez une séquence ADN brute, une notation HGVS (c./p.) ou un identifiant dbSNP (rsXXX) — l'IA effectue une annotation VEP complète avec scores pathogénicité, classification ACMG et implications thérapeutiques.": "Paste a raw DNA sequence, an HGVS notation (c./p.) or a dbSNP identifier (rsXXX) — the AI performs a full VEP annotation with pathogenicity scores, ACMG classification and therapeutic implications.",
"Gène / contexte (optionnel)": "Gene / context (optional)",
"🧬 Analyser": "🧬 Analyze",
"🤖 Analyse IA — Rapport NGS complet": "🤖 AI analysis — Full NGS report",
"Collez votre rapport NGS complet (texte brut, VCF, ou résumé) — l'IA extrait les variants, les classe selon ACMG 2015 et génère les recommandations cliniques.": "Paste your full NGS report (plain text, VCF or summary) — the AI extracts the variants, classifies them according to ACMG 2015 and generates clinical recommendations.",
"Contexte clinique (optionnel)": "Clinical context (optional)",
"🧬 Analyser avec IA": "🧬 Analyze with AI",
"🔢 Analyse CNV — Amplifications & Délétions": "🔢 CNV analysis — Amplifications & Deletions",
"Collez vos données CNV (texte, TSV, VCF) — l'IA détecte amplifications, délétions et leurs cibles thérapeutiques.": "Paste your CNV data (text, TSV, VCF) — the AI detects amplifications, deletions and their therapeutic targets.",
"📁 Fichier": "📁 File",
"🔢 Analyser": "🔢 Analyze",
"🔀 Fusions Géniques — ALK · ROS1 · NTRK · RET": "🔀 Gene fusions — ALK · ROS1 · NTRK · RET",
"Collez votre rapport de fusions (RNA-seq, panel ADN) — l'IA identifie les fusions oncogéniques et les thérapies ciblées.": "Paste your fusion report (RNA-seq, DNA panel) — the AI identifies oncogenic fusions and targeted therapies.",
"🔀 Analyser": "🔀 Analyze",
"✍️ Signatures Mutationnelles COSMIC": "✍️ COSMIC mutational signatures",
"Collez vos données de signatures (SBS, DBS, ID) — l'IA prédit la sensibilité à l'immunothérapie et aux inhibiteurs PARP.": "Paste your signature data (SBS, DBS, ID) — the AI predicts sensitivity to immunotherapy and PARP inhibitors.",
"✍️ Analyser": "✍️ Analyze",
"🏥 Tumeur Board IA — Synthèse multi-omique RCP": "🏥 AI Tumour Board — Multi-omic MTB summary",
"Synthétise automatiquement toutes vos analyses (NGS + CNV + Fusions + Signatures) en une décision thérapeutique structurée, prête pour la Réunion de Concertation Pluridisciplinaire (RCP).": "Automatically summarises all your analyses (NGS + CNV + Fusions + Signatures) into a structured therapeutic decision, ready for the Multidisciplinary Tumour Board (MTB).",
"Informations patient (optionnel)": "Patient information (optional)",
"🏥 Lancer MTB": "🏥 Run MTB",
"💡 Analysez d'abord NGS, CNV, Fusions et/ou Signatures ci-dessus — le Tumeur Board synthétisera automatiquement tous les résultats.": "💡 First analyse NGS, CNV, Fusions and/or Signatures above — the Tumour Board will automatically summarise all results.",
"💊 Comparateur Thérapeutique IA": "💊 AI therapy comparator",
"Entrez un profil génomique — l'IA compare toutes les options thérapeutiques disponibles avec niveaux de preuve, taux de réponse et guidelines ESMO/NCCN.": "Enter a genomic profile — the AI compares all available therapeutic options with levels of evidence, response rates and ESMO/NCCN guidelines.",
"Type de cancer": "Cancer type",
"Contexte clinique": "Clinical context",
"💊 Comparer les thérapies": "💊 Compare therapies",
"🧮 Score HRD Avancé — LOH · TAI · LST": "🧮 Advanced HRD score — LOH · TAI · LST",
"Calculez le score HRD complet (LOH + TAI + LST) depuis vos données CNV — détermine l'éligibilité aux inhibiteurs PARP et la sensibilité au platine.": "Calculate the full HRD score (LOH + TAI + LST) from your CNV data — determines eligibility for PARP inhibitors and platinum sensitivity.",
"🧮 Calculer HRD": "🧮 Calculate HRD",
"⚖️ Classificateur ACMG/AMP 2015 — Richards S et al. Genetics in Medicine 2015;17:405-424": "⚖️ ACMG/AMP 2015 classifier — Richards S et al. Genetics in Medicine 2015;17:405-424",
"Sélectionnez les critères présents pour ce variant. La classification sera calculée selon les règles ACMG/AMP 2015.": "Select the criteria met by this variant. The classification will be computed according to the ACMG/AMP 2015 rules.",
"Référence :": "Reference:",
"· Mise à jour Tavtigian SV et al. 2020.": "· Update Tavtigian SV et al. 2020.",
"🤖 Interpréter avec IA": "🤖 Interpret with AI",
"🗑️ Effacer": "🗑️ Clear",
"🗑 Effacer": "🗑 Clear",
"↩ Effacer": "↩ Clear",
"Effacer": "Clear",
"— PubMed · ClinVar · gnomAD r4 · OMIM enrichissent chaque réponse automatiquement.": "— PubMed · ClinVar · gnomAD r4 · OMIM automatically enrich every answer.",
"🧬 Bienvenue ! Posez vos questions en Oncogénomique Clinique.": "🧬 Welcome! Ask your clinical oncogenomics questions.",
"Envoyer": "Send",
"📂 Formats supportés :": "📂 Supported formats:",
"Claude AI analyse le contenu génomique et produit une interprétation ACMG, une pharmacogénomique et des recommandations cliniques.": "Claude AI analyses the genomic content and produces an ACMG interpretation, pharmacogenomics and clinical recommendations.",
"Gène *": "Gene *",
"📊 TMB · MSI · Signatures Mutationnelles": "📊 TMB · MSI · Mutational signatures",
"ℹ️ Entrez les valeurs de votre rapport NGS tumoral. Le calcul suit les guidelines ESMO/ASCO 2022.": "ℹ️ Enter the values from your tumour NGS report. The calculation follows ESMO/ASCO 2022 guidelines.",
"Seuil élevé: ≥10 mut/Mb (ESMO)": "High threshold: ≥10 mut/Mb (ESMO)",
"MSI-L — Instabilité faible": "MSI-L — Low instability",
"MSI-H — Instabilité élevée": "MSI-H — High instability",
"Type tumoral": "Tumour type",
"Signatures mutationnelles détectées (optionnel)": "Detected mutational signatures (optional)",
"📊 Interpréter TMB/MSI/Signatures": "📊 Interpret TMB/MSI/Signatures",
"⚗️ Interactions Médicamenteuses — CPIC Guidelines": "⚗️ Drug interactions — CPIC guidelines",
"ℹ️ Vérification des interactions pharmacogénomiques selon CPIC (Clinical Pharmacogenomics Implementation Consortium) — Niveau A et B uniquement.": "ℹ️ Pharmacogenomic interaction check according to CPIC (Clinical Pharmacogenomics Implementation Consortium) — Levels A and B only.",
"Gène / Phénotype métabolique": "Gene / Metaboliser phenotype",
"CYP2D6 — Métaboliseur lent (PM)": "CYP2D6 — Poor metaboliser (PM)",
"CYP2D6 — Métaboliseur ultra-rapide (UM)": "CYP2D6 — Ultrarapid metaboliser (UM)",
"CYP2C19 — Métaboliseur lent (PM)": "CYP2C19 — Poor metaboliser (PM)",
"CYP2C19 — Métaboliseur rapide (RM)": "CYP2C19 — Rapid metaboliser (RM)",
"DPYD — Déficit (risque 5-FU)": "DPYD — Deficiency (5-FU risk)",
"TPMT — Déficit (risque thiopurines)": "TPMT — Deficiency (thiopurine risk)",
"UGT1A1*28 — Risque irinotécan": "UGT1A1*28 — Irinotecan risk",
"SLCO1B1 — Risque statines/myopathie": "SLCO1B1 — Statin/myopathy risk",
"G6PD — Déficit (risque hémolytiques)": "G6PD — Deficiency (haemolysis risk)",
"Médicament(s) envisagé(s)": "Drug(s) considered",
"⚗️ Vérifier interactions CPIC": "⚗️ Check CPIC interactions",
"🌲 Arbre Décisionnel ESMO — Thérapie selon Profil Moléculaire": "🌲 ESMO decision tree — Therapy by molecular profile",
"ℹ️ Algorithme thérapeutique basé sur les guidelines ESMO 2023-2024. Résultat à valider en RCP multidisciplinaire.": "ℹ️ Therapeutic algorithm based on ESMO 2023-2024 guidelines. Result to be validated by a multidisciplinary tumour board.",
"NSCLC — Cancer du poumon non à petites cellules": "NSCLC — Non-small cell lung cancer",
"Cancer du sein HR+ HER2-": "HR+ HER2- breast cancer",
"Cancer du sein HER2+": "HER2+ breast cancer",
"Cancer du sein triple négatif": "Triple-negative breast cancer",
"Cancer colorectal": "Colorectal cancer",
"Cancer de la prostate": "Prostate cancer",
"Cancer de l'ovaire": "Ovarian cancer",
"Mélanome": "Melanoma",
"Cancer du pancréas": "Pancreatic cancer",
"Stade": "Stage",
"Stade I-II (localisé)": "Stage I-II (localised)",
"Stade III (localement avancé)": "Stage III (locally advanced)",
"Stade IV (métastatique)": "Stage IV (metastatic)",
"Variants/Biomarqueurs identifiés": "Identified variants/biomarkers",
"Ligne de traitement": "Line of therapy",
"1ère ligne": "1st line",
"2ème ligne": "2nd line",
"3ème ligne et au-delà": "3rd line and beyond",
"Adjuvant / Néoadjuvant": "Adjuvant / Neoadjuvant",
"🌲 Générer arbre décisionnel ESMO": "🌲 Generate ESMO decision tree",
"Chaque clinicien consulte en temps réel :": "Each clinician consults in real time:",
"avant de répondre.": "before answering.",
"🔒 Outil d'aide à la décision clinique — Les recommandations doivent être validées par le clinicien responsable.": "🔒 Clinical decision support tool — Recommendations must be validated by the responsible clinician.",
"Décrivez le cas clinique ou posez votre question :": "Describe the clinical case or ask your question:",
"🔄 Nouvelle consultation": "🔄 New consultation",
"🕐 Historique": "🕐 History",
"🎙️ Enregistrer patient": "🎙️ Record patient",
"Paroles du patient en temps réel…": "Patient's words in real time…",
"⚡ Analyser ce que le patient a dit": "⚡ Analyse what the patient said",
"✏️ Notes clinicien": "✏️ Clinician notes",
"(↵ = horodater)": "(↵ = timestamp)",
"+ Symptôme": "+ Symptom",
"+ Traitement": "+ Treatment",
"+ À explorer": "+ To explore",
"💾 Exporter": "💾 Export",
"📤 Envoyer au clinicien": "📤 Send to clinician",
"🎗️ Score Manchester & Tyrer-Cuzick — Risque héréditaire BRCA/Lynch": "🎗️ Manchester & Tyrer-Cuzick score — Hereditary BRCA/Lynch risk",
"Évaluation du risque héréditaire de cancer du sein/ovaire selon le score Manchester (BRCA1/2) et le modèle Tyrer-Cuzick. Seuil clinique NICE/NCCN : Manchester ≥15 → test génétique indiqué.": "Assessment of hereditary breast/ovarian cancer risk using the Manchester score (BRCA1/2) and the Tyrer-Cuzick model. NICE/NCCN clinical threshold: Manchester ≥15 → genetic testing indicated.",
"👤 Informations patient": "👤 Patient information",
"Âge actuel": "Current age",
"Sexe": "Sex",
"Femme": "Female",
"Homme": "Male",
"Cancer personnel": "Personal cancer history",
"Aucun": "None",
"Sein ≤50 ans": "Breast ≤50 years",
"Sein >50 ans": "Breast >50 years",
"Sein bilatéral": "Bilateral breast",
"Ovaire": "Ovary",
"Sein (homme)": "Breast (male)",
"Sein triple négatif ≤40 ans": "Triple-negative breast ≤40 years",
"👨‍👩‍👧 Antécédents familiaux": "👨‍👩‍👧 Family history",
"Cancers 1er degré (mère, sœur, fille)": "1st-degree cancers (mother, sister, daughter)",
"Ovaire (tout âge)": "Ovary (any age)",
"Sein masculin": "Male breast",
"Cancers 2ème degré (gd-mère, tante)": "2nd-degree cancers (grandmother, aunt)",
"Sein (tout âge)": "Breast (any age)",
"Mutation connue dans la famille": "Known familial mutation",
"Aucune connue": "None known",
"BRCA1 pathogène": "BRCA1 pathogenic",
"BRCA2 pathogène": "BRCA2 pathogenic",
"PALB2 pathogène": "PALB2 pathogenic",
"CHEK2 pathogène": "CHEK2 pathogenic",
"Origine ethnique": "Ancestry",
"Population générale": "General population",
"Ashkénaze (risque x5 BRCA)": "Ashkenazi (5x BRCA risk)",
"Africaine/Sénégalaise": "African/Senegalese",
"Hispanique/Latino": "Hispanic/Latino",
"🎗️ Calculer Score Manchester + Tyrer-Cuzick": "🎗️ Calculate Manchester + Tyrer-Cuzick score",
"⚖️ Comparateur de variants — Analyse multi-critères ACMG": "⚖️ Variant comparator — ACMG multi-criteria analysis",
"Comparez jusqu'à 3 variants côte à côte selon les critères ACMG/AMP 2015, scores pathogénicité (REVEL, CADD, ClinVar) et implications thérapeutiques.": "Compare up to 3 variants side by side using ACMG/AMP 2015 criteria, pathogenicity scores (REVEL, CADD, ClinVar) and therapeutic implications.",
"Classe ACMG...": "ACMG class...",
"Pathogène (5)": "Pathogenic (5)",
"Probablement pathogène (4)": "Likely pathogenic (4)",
"Probablement bénin (2)": "Likely benign (2)",
"Bénin (1)": "Benign (1)",
"VARIANT 3 (optionnel)": "VARIANT 3 (optional)",
"⚖️ Comparer avec IA": "⚖️ Compare with AI",
"🎯 Prédiction de Survenue des Cancers — Modèle IA Multi-facteurs": "🎯 Cancer occurrence prediction — Multi-factor AI model",
"Modèle prédictif intégrant facteurs génétiques, cliniques, environnementaux et démographiques pour estimer le risque de survenue de cancer à 5, 10 et 20 ans. Basé sur les cohortes PLCO, NLST, UK Biobank, H3Africa et AWI-Gen.": "Predictive model combining genetic, clinical, environmental and demographic factors to estimate cancer risk at 5, 10 and 20 years. Based on the PLCO, NLST, UK Biobank, H3Africa and AWI-Gen cohorts.",
"⚕️ Outil d'aide à la décision — ne remplace pas l'évaluation clinique spécialisée.": "⚕️ Decision support tool — does not replace specialist clinical assessment.",
"👤 Profil patient": "👤 Patient profile",
"Âge": "Age",
"Européenne": "European",
"Africaine subsaharienne": "Sub-Saharan African",
"Afrique de l'Ouest / Sénégal": "West Africa / Senegal",
"Afrique du Nord / Maghreb": "North Africa / Maghreb",
"Asiatique": "Asian",
"Hispanique": "Hispanic",
"Tabagisme": "Smoking",
"Non-fumeur": "Non-smoker",
"Ex-fumeur (arrêt >1 an)": "Former smoker (quit >1 year)",
"Fumeur léger (<20 paq/an)": "Light smoker (<20 pack-years)",
"Fumeur lourd (≥20 paq/an)": "Heavy smoker (≥20 pack-years)",
"IMC (kg/m²)": "BMI (kg/m²)",
"Alcool": "Alcohol",
"<2 verres/jour": "<2 drinks/day",
"≥2 verres/jour": "≥2 drinks/day",
"🧬 Facteurs génétiques": "🧬 Genetic factors",
"Mutations connues": "Known mutations",
"Antécédents familiaux (1er degré)": "Family history (1st degree)",
"Cancer sein": "Breast cancer",
"Cancer poumon": "Lung cancer",
"Cancer prostate": "Prostate cancer",
"Cancer ovaire": "Ovarian cancer",
"Expositions professionnelles": "Occupational exposures",
"Amiante / Mésothéliome": "Asbestos / Mesothelioma",
"Benzène / Leucémies": "Benzene / Leukaemia",
"UV intense (mélanome)": "Intense UV (melanoma)",
"Radiations ionisantes": "Ionising radiation",
"Infections oncogéniques": "Oncogenic infections",
"HPV (col utérin)": "HPV (cervix)",
"VHB/VHC (foie)": "HBV/HCV (liver)",
"VIH (Kaposi, lymphomes)": "HIV (Kaposi, lymphomas)",
"H. pylori (estomac)": "H. pylori (stomach)",
"Contexte africain spécifique": "Specific African context",
"Aflatoxine (foie)": "Aflatoxin (liver)",
"Schistosome (vessie)": "Schistosoma (bladder)",
"Drépanocytose": "Sickle cell disease",
"🎯 Prédire le risque de cancer — Analyse IA multi-facteurs": "🎯 Predict cancer risk — Multi-factor AI analysis",
"☢️ Analyse Radiographie & Imagerie — IA Diagnostique": "☢️ X-ray & imaging analysis — Diagnostic AI",
"Analyse par IA des images médicales (radiographies, scanner, IRM) — détection de masses suspectes, lésions, anomalies morphologiques avec corrélation oncogénomique.": "AI analysis of medical images (X-ray, CT, MRI) — detection of suspicious masses, lesions and morphological abnormalities with oncogenomic correlation.",
"🔒 Usage clinique — validation radiologiste/oncologue requise avant toute décision.": "🔒 Clinical use — radiologist/oncologist validation required before any decision.",
"Type d'imagerie": "Imaging type",
"Radiographie thoracique (Rx)": "Chest X-ray",
"Scanner thoracique (TDM)": "Chest CT",
"Scanner abdomino-pelvien": "Abdominopelvic CT",
"IRM mammaire": "Breast MRI",
"IRM cérébrale": "Brain MRI",
"IRM prostate (PI-RADS)": "Prostate MRI (PI-RADS)",
"Mammographie (BI-RADS)": "Mammography (BI-RADS)",
"Échographie (thyroïde/abdomen)": "Ultrasound (thyroid/abdomen)",
"PET-scan / TEP-TDM": "PET scan / PET-CT",
"Scintigraphie osseuse": "Bone scintigraphy",
"Radiographie pelvienne / bassin": "Pelvic X-ray",
"Radiographie rachis (colonne)": "Spine X-ray",
"Radiographie osseuse (membres)": "Bone X-ray (limbs)",
"Radiographie abdomen (ASP)": "Abdominal X-ray",
"Radiographie crânienne": "Skull X-ray",
"Scanner cérébral": "Brain CT",
"Scanner rachis": "Spine CT",
"Scanner osseux / squelette": "Bone / skeletal CT",
"Scanner cervical / ORL": "Neck / ENT CT",
"IRM pelvienne": "Pelvic MRI",
"IRM hépatique": "Liver MRI",
"IRM rachis": "Spine MRI",
"IRM ostéo-articulaire": "Musculoskeletal MRI",
"IRM cervicale / ORL": "Neck / ENT MRI",
"Échographie thyroïde (TIRADS)": "Thyroid ultrasound (TIRADS)",
"Échographie pelvienne": "Pelvic ultrasound",
"Échographie hépatique": "Liver ultrasound",
"Uro-scanner (voies urinaires)": "CT urography",
"Coloscopie virtuelle (coloscanner)": "Virtual colonoscopy (CT colonography)",
"Déposer une image médicale": "Drop a medical image",
"Rx · TDM · IRM · Mammo · Echo — JPG, PNG, DICOM": "X-ray · CT · MRI · Mammo · Ultrasound — JPG, PNG, DICOM",
"Parcourir": "Browse",
"☢️ Analyser avec IA": "☢️ Analyze with AI",
"📄 Rapport PDF": "📄 PDF report",
"Chargement...": "Loading...",
"🔬 Corrélation Morphologie–Génétique": "🔬 Morphology–Genetics correlation",
"Upload d'image histologique (HE, IHC, FISH) → Analyse IA : grade, IHC, mutations probables, guidelines.": "Upload a histology image (H&E, IHC, FISH) → AI analysis: grade, IHC, likely mutations, guidelines.",
"🔒 Usage clinique — validation anatomopathologiste requise.": "🔒 Clinical use — pathologist validation required.",
"🎀 Sein": "🎀 Breast",
"🟤 Mélanome": "🟤 Melanoma",
"🟣 Lymphome": "🟣 Lymphoma",
"🟡 Pédiatrique": "🟡 Paediatric",
"🌿 Tumeur rare": "🌿 Rare tumour",
"Coloration": "Stain",
"H&E — Hématoxyline-Éosine": "H&E — Haematoxylin-Eosin",
"IHC — Immunohistochimie": "IHC — Immunohistochemistry",
"FISH — Hybridation in situ": "FISH — In situ hybridisation",
"Ki67 — Prolifération": "Ki67 — Proliferation",
"Trichrome de Masson": "Masson's trichrome",
"Déposer une image histologique": "Drop a histology image",
"✏️ Annoter": "✏️ Annotate",
"⚖️ Avant/Après": "⚖️ Before/After",
"⚖️ Comparaison Avant / Après traitement": "⚖️ Before / After treatment comparison",
"📁 Cliquer pour charger": "📁 Click to upload",
"🔬 Analyser les deux images avec IA": "🔬 Analyze both images with AI",
"✏️ Annotation interactive": "✏️ Interactive annotation",
"→ Flèche": "→ Arrow",
"○ Cercle": "○ Circle",
"T Texte": "T Text",
"💾 Sauvegarder": "💾 Save",
"Cliquez et glissez pour annoter. Les annotations sont incluses dans le rapport PDF.": "Click and drag to annotate. Annotations are included in the PDF report.",
"📍 Trajectoire de soin patient": "📍 Patient care pathway",
"📄 Exporter PDF": "📄 Export PDF",
"📋 Rapport Complet": "📋 Full report",
"👥 Partager": "👥 Share",
"👤 Choisir un patient": "👤 Choose a patient",
"Sélectionnez un patient pour voir sa trajectoire de soin": "Select a patient to view their care pathway",
"Historique des analyses NGS, ACMG, consultations et décisions thérapeutiques": "History of NGS and ACMG analyses, consultations and therapeutic decisions",
"👤 Sélectionner un patient": "👤 Select a patient",
"➕ Ajouter une étape": "➕ Add a step",
"Type d'analyse *": "Analysis type *",
"🗂️ Interprétation NGS": "🗂️ NGS interpretation",
"📊 Analyse CNV": "📊 CNV analysis",
"💊 Pharmacogénomique": "💊 Pharmacogenomics",
"🏥 Décision RCP": "🏥 Tumour board decision",
"💉 Décision thérapeutique": "💉 Therapeutic decision",
"🔄 Suivi / Réévaluation": "🔄 Follow-up / Reassessment",
"📝 Autre": "📝 Other",
"Titre *": "Title *",
"Résumé clinique": "Clinical summary",
"Classification / Résultat": "Classification / Result",
"— Non classifié —": "— Unclassified —",
"🔴 Pathogène": "🔴 Pathogenic",
"🟠 Probablement pathogène": "🟠 Likely pathogenic",
"🟡 VUS (signification incertaine)": "🟡 VUS (uncertain significance)",
"🟢 Probablement bénin": "🟢 Likely benign",
"✅ Bénin": "✅ Benign",
"💉 Traitement initié": "💉 Treatment started",
"📈 Réponse partielle": "📈 Partial response",
"✅ Réponse complète": "✅ Complete response",
"➕ Ajouter à la trajectoire": "➕ Add to pathway",
"🌳 Arbre généalogique — Conseil génétique interactif": "🌳 Pedigree — Interactive genetic counselling",
"Ajoutez les membres de la famille, indiquez les atteintes et calculez automatiquement le risque génétique.": "Add family members, mark affected individuals and automatically calculate genetic risk.",
"BRCA1/2 — Sein / Ovaire": "BRCA1/2 — Breast / Ovary",
"Lynch — Colorectal / Endomètre": "Lynch — Colorectal / Endometrium",
"PALB2 — Cancer du sein": "PALB2 — Breast cancer",
"⭕ Femme non atteinte": "⭕ Unaffected female",
"⬜ Homme non atteint": "⬜ Unaffected male",
"🔴 Atteint(e)": "🔴 Affected",
"🔵 Porteur": "🔵 Carrier",
"⬛ Décédé": "⬛ Deceased",
"· Clic = changer statut · Clic droit = supprimer": "· Click = change status · Right-click = delete",
"Cliquez pour ajouter un membre": "Click to add a member",
"Utilisez les boutons rapides ci-dessous": "Use the quick buttons below",
"🔒 Données stockées localement dans votre navigateur uniquement — aucune transmission.": "🔒 Data stored locally in your browser only — nothing is transmitted.",
"✅ Version 7.0 — Actuel": "✅ Version 7.0 — Current",
"Outils cliniques complets": "Complete clinical tools",
"✅ Recherche PubMed sans limite d'articles": "✅ PubMed search with no article limit",
"✅ Classificateur ACMG 2015 complet": "✅ Full ACMG 2015 classifier",
"✅ Trajectoire de soin patient": "✅ Patient care pathway",
"✅ Dashboard analytique temps réel": "✅ Real-time analytics dashboard",
"✅ Mutations fondatrices (6 populations)": "✅ Founder mutations (6 populations)",
"✅ Comparaison guidelines ACMG/ENIGMA/NCCN": "✅ ACMG/ENIGMA/NCCN guideline comparison",
"✅ Export CSV + PDF enrichi": "✅ CSV + enriched PDF export",
"🤖 IA Clinique": "🤖 Clinical AI",
"✅ Analyse fichiers VCF/CSV/FASTA par IA": "✅ AI analysis of VCF/CSV/FASTA files",
"🔜 Batch annotation VCF": "🔜 Batch VCF annotation",
"🚀 Classification ACMG auto par IA": "🚀 Automatic ACMG classification by AI",
"Transcription automatique en temps réel": "Real-time automatic transcription",
"Parlez en français — le texte apparaît instantanément. Utilisez Chrome ou Edge.": "Speak — the text appears instantly. Use Chrome or Edge.",
"⚠️ Les données audio restent locales — aucun envoi vers un serveur externe.": "⚠️ Audio data stays local — nothing is sent to an external server.",
"Type de consultation…": "Consultation type…",
"Consultation oncogénétique": "Oncogenetics consultation",
"Oncologie — thérapies ciblées": "Oncology — targeted therapies",
"Génétique clinique": "Clinical genetics",
"Anatomo-pathologie": "Pathology",
"Hémato-oncologie": "Haemato-oncology",
"Médecine interne": "Internal medicine",
"Médecine générale": "General practice",
"RCP multidisciplinaire": "Multidisciplinary tumour board",
"Démarrer": "Start",
"Transcription en direct": "Live transcription",
"La transcription apparaîtra ici dès que vous commencerez à parler…": "The transcription will appear here as soon as you start speaking…",
"Microphone non actif": "Microphone inactive",
"⚡ Analyser avec l'IA": "⚡ Analyze with AI",
"📋 Copier": "📋 Copy",
"💾 Exporter note clinique": "💾 Export clinical note",
"Notes cliniques structurées": "Structured clinical notes",
"+ Symptômes": "+ Symptoms",
"+ Douleur": "+ Pain",
"+ ATCD familiaux": "+ Family history",
"+ Allergie": "+ Allergy",
"+ Posologie": "+ Dosage",
"+ Biomarqueur": "+ Biomarker",
"+ Plan thérapeutique": "+ Treatment plan",
"Historique des analyses récentes": "Recent analysis history",
"Alertes reclassification ClinVar": "ClinVar reclassification alerts",
"Modifier mon profil": "Edit my profile",
"Configurer votre clé API Claude": "Configure your Claude API key",
"Se déconnecter": "Sign out",
"Sauvegarder la recherche": "Save search",
"Coller une 2ème séquence pour comparer et détecter mutations, ratio Ts/Tv…": "Paste a 2nd sequence to compare and detect mutations, Ts/Tv ratio…",
"rsID, HGVSc ou position (ex: rs80357906)": "rsID, HGVSc or position (e.g. rs80357906)",
"PMID, DOI ou terme (ex: BRCA1 pathogenic)": "PMID, DOI or term (e.g. BRCA1 pathogenic)",
"Collez ici votre rapport NGS (texte libre, format FASTQ, VCF ou rapport laboratoire)…": "Paste your NGS report here (free text, FASTQ, VCF or lab report)…",
"Ex: Femme 42 ans, cancer sein stade II, BRCA inconnu...": "E.g. 42-year-old woman, stage II breast cancer, BRCA unknown...",
"Contexte clinique (optionnel)...": "Clinical context (optional)...",
"Ex: Femme 52 ans, adénocarcinome pulmonaire stade IV, non-fumeuse, PS 1...": "E.g. 52-year-old woman, stage IV lung adenocarcinoma, non-smoker, PS 1...",
"Ex: NSCLC, Cancer sein, Colorectal...": "E.g. NSCLC, Breast cancer, Colorectal...",
"Ex: Stade IV, PS 1, 2ème ligne...": "E.g. Stage IV, PS 1, 2nd line...",
"Contexte clinique (ex: Cancer sein triple négatif, BRCA2 muté)...": "Clinical context (e.g. triple-negative breast cancer, BRCA2 mutated)...",
"Ex: Quelle est la signification clinique d'un variant BRCA1 PVS1 ?": "E.g. What is the clinical significance of a BRCA1 PVS1 variant?",
"Ex: Y a-t-il des variants pathogènes dans BRCA1 ou BRCA2 ?": "E.g. Are there pathogenic variants in BRCA1 or BRCA2?",
"Ex: erlotinib, olaparib…": "E.g. erlotinib, olaparib…",
"Ex: Colorectal, NSCLC...": "E.g. Colorectal, NSCLC...",
"Ex: Tamoxifène, Irinotecan, 5-FU...": "E.g. Tamoxifen, Irinotecan, 5-FU...",
"Ex: EGFR L858R, BRCA1 pathogène, MSI-H, TMB-H, PDL1 80%...": "E.g. EGFR L858R, BRCA1 pathogenic, MSI-H, TMB-H, PDL1 80%...",
"Rechercher clinicien…": "Search clinician…",
"Ex: Patiente 42 ans, BRCA1 c.5266dupC pathogène confirmé, cancer sein T2N0M0 triple négatif. Quels traitements ciblés recommandez-vous ? Quels essais cliniques en cours ?": "E.g. 42-year-old patient, confirmed pathogenic BRCA1 c.5266dupC, T2N0M0 triple-negative breast cancer. Which targeted treatments do you recommend? Which clinical trials are ongoing?",
"Prenez vos notes pendant que le patient parle… (↵ pour horodater)": "Take notes while the patient speaks… (↵ to timestamp)",
"Gène (ex: BRCA1)": "Gene (e.g. BRCA1)",
"HGVS (ex: c.5266dupC)": "HGVS (e.g. c.5266dupC)",
"Gène (ex: TP53)": "Gene (e.g. TP53)",
"Gène (ex: EGFR)": "Gene (e.g. EGFR)",
"Ex: Masse 2cm LSD, patient 65 ans fumeur...": "E.g. 2 cm RUL mass, 65-year-old smoker...",
"Ex: Femme 45 ans, masse 2cm, ménopausée...": "E.g. 45-year-old postmenopausal woman, 2 cm mass...",
"Rechercher une tumeur, gène ou mutation...": "Search for a tumour, gene or mutation...",
"Ex: BRCA1 c.5266dupC — Pathogène": "E.g. BRCA1 c.5266dupC — Pathogenic",
"Résumé de l'analyse et conclusions principales...": "Analysis summary and main conclusions...",
"Collez ici un abstract, un paragraphe ou un rapport clinique extrait d'un article scientifique...": "Paste an abstract, a paragraph or a clinical report from a scientific article here...",
"Nom du patient": "Patient name",
"Ajoutez vos observations — ou cliquez sur un tag pour insérer rapidement…": "Add your observations — or click a tag to insert quickly…",
"SenGenoScope — Dossiers patients": "SenGenoScope — Patient records",
"← Plateforme": "← Platform",
"Dossiers patients": "Patient records",
"Gérez et consultez les dossiers génomiques de vos patients": "Manage and review your patients' genomic records",
"Ce mois": "This month",
"Types d'analyse": "Analysis types",
"Tous les cancers": "All cancers",
"Sein": "Breast",
"Poumon": "Lung",
"Leucémie": "Leukaemia",
"Lymphome": "Lymphoma",
"Pancréas": "Pancreas",
"+ Nouveau patient": "+ New patient",
"Chargement des dossiers...": "Loading records...",
"Nouveau dossier patient": "New patient record",
"Code patient *": "Patient code *",
"Masculin": "Male",
"Féminin": "Female",
"Autre": "Other",
"Prénom": "First name",
"Nom": "Last name",
"Date de naissance": "Date of birth",
"Notes cliniques": "Clinical notes",
"Annuler": "Cancel",
"Créer le dossier": "Create record",
"Rechercher par nom, code, cancer...": "Search by name, code, cancer...",
"Sein, Poumon...": "Breast, Lung...",
"Antécédents, traitements en cours...": "History, current treatments...",
"Erreur": "Error",
"Erreur de chargement": "Loading error",
"Aucun dossier patient": "No patient records",
"Créez votre premier dossier patient ou sauvegardez une analyse depuis la plateforme.": "Create your first patient record or save an analysis from the platform.",
"Patient anonyme": "Anonymous patient",
"Cancer non précisé": "Cancer not specified",
"Code patient requis": "Patient code required",
"Création...": "Creating...",
"SenGenoScope — Dossier patient": "SenGenoScope — Patient record",
"← Dossiers": "← Records",
"🚀 Lancer une analyse": "🚀 Start an analysis",
"Analyses genomiques": "Genomic analyses",
"Fusions géniques": "Gene fusions",
"Tumeur Board MTB": "Molecular Tumour Board (MTB)",
"Créé le": "Created on",
"Définir comme patient actif": "Set as active patient",
"+ Nouvelle analyse": "+ New analysis",
"Supprimer le dossier": "Delete record",
"SenGenoScope — Connexion": "SenGenoScope — Sign in",
"Oncogénomique clinique — Plateforme sécurisée": "Clinical oncogenomics — Secure platform",
"Connexion": "Sign in",
"Créer un compte": "Create an account",
"Email professionnel": "Work email",
"Mot de passe": "Password",
"Se connecter": "Sign in",
"Prénom et nom": "Full name",
"Rôle": "Role",
"Médecin": "Physician",
"Biologiste": "Biologist",
"Chercheur": "Researcher",
"Institution / Hôpital": "Institution / Hospital",
"Confirmer": "Confirm",
"Créer mon compte": "Create my account",
"medecin@hopital.sn": "doctor@hospital.org",
"CHU de Dakar, Institut Curie...": "University hospital, research institute...",
"Min. 8 caractères": "Min. 8 characters",
"Connexion...": "Signing in...",
"Compte créé ! Vérifiez votre email puis connectez-vous.": "Account created! Check your email, then sign in.",
"Connexion réussie!": "Signed in!",
"Email et mot de passe requis": "Email and password required",
"Erreur de connexion": "Sign-in error",
"Erreur inscription": "Registration error",
"Les mots de passe ne correspondent pas": "Passwords do not match",
"Mot de passe minimum 8 caractères": "Password must be at least 8 characters",
"Email ou mot de passe incorrect": "Incorrect email or password",
"SenGenoScope — Bienvenue": "SenGenoScope — Welcome",
"Oncogénomique clinique — Configuration initiale": "Clinical oncogenomics — Initial setup",
"Bienvenue sur SenGenoScope !": "Welcome to SenGenoScope!",
"La plateforme d'oncogénomique clinique avec 30+ modules IA. Configurons votre compte en 3 étapes rapides.": "The clinical oncogenomics platform with 30+ AI modules. Let's set up your account in 3 quick steps.",
"Analyse NGS, CNV, Fusions, Signatures": "NGS, CNV, fusion and signature analysis",
"Classification ACMG automatique et recommandations cliniques": "Automatic ACMG classification and clinical recommendations",
"Tumeur Board IA (MTB)": "AI Tumour Board (MTB)",
"Synthèse multi-omique prête pour la RCP": "Multi-omic summary ready for the tumour board",
"Comparateur thérapeutique + HRD": "Therapy comparator + HRD",
"Options thérapeutiques avec niveaux de preuve ESMO/NCCN": "Therapeutic options with ESMO/NCCN levels of evidence",
"Dossiers patients sécurisés": "Secure patient records",
"Stockage Supabase chiffré, accès par institution": "Encrypted Supabase storage, access by institution",
"Commencer la configuration →": "Start setup →",
"Votre clé API Claude": "Your Claude API key",
"🔑 Obtenez votre clé sur": "🔑 Get your key at",
"Clé API Anthropic": "Anthropic API key",
"Enregistrer ma clé →": "Save my key →",
"Passer cette étape (configurable plus tard via ⚙️)": "Skip this step (can be configured later via ⚙️)",
"Créer votre premier dossier patient": "Create your first patient record",
"Optionnel — vous pouvez le faire directement depuis la plateforme. Cela vous montre comment fonctionne le système de dossiers.": "Optional — you can do this directly from the platform. It shows you how the record system works.",
"Créer le dossier et continuer →": "Create record and continue →",
"Accéder directement à la plateforme": "Go straight to the platform",
"Dépistage hépatite B — SenGenoScope": "Hepatitis B screening — SenGenoScope",
"🩺 Dépistage clinique — Hépatite B": "🩺 Clinical screening — Hepatitis B",
"Outil d'orientation et de stratification du risque · Contexte sénégalais": "Risk orientation and stratification tool · Senegalese context",
"Qui êtes-vous ?": "Who are you?",
"Cet outil adapte ses recommandations selon votre profil. Sélectionnez celui qui vous correspond.": "This tool adapts its recommendations to your profile. Select the one that fits you.",
"Généraliste ou spécialiste, recommandations cliniques détaillées": "GP or specialist, detailed clinical recommendations",
"Agent de santé communautaire": "Community health worker",
"Messages d'orientation simplifiés": "Simplified guidance messages",
"Patient / Grand public": "Patient / General public",
"Auto-évaluation, langage accessible": "Self-assessment, plain language",
"Information importante": "Important information",
"⚠️ Cet outil ne pose AUCUN diagnostic médical.": "⚠️ This tool does NOT make any medical diagnosis.",
"Il propose une stratification du risque basée sur des facteurs publiés. Toute personne identifiée à risque, ou inquiète de ses symptômes, doit consulter un médecin pour une évaluation clinique complète et un test sérologique. Aucune décision thérapeutique ne doit reposer sur ses seuls résultats.": "It offers a risk stratification based on published factors. Anyone identified as at risk, or worried about their symptoms, should see a doctor for a full clinical assessment and a serological test. No treatment decision should rely on its results alone.",
"Confidentialité :": "Privacy:",
"aucune donnée nominative ne vous sera demandée. Aucune information n'est stockée sur un serveur. Tout reste dans votre navigateur.": "no identifying data will be requested. No information is stored on a server. Everything stays in your browser.",
"En continuant, vous reconnaissez avoir compris ces limitations.": "By continuing, you acknowledge that you understand these limitations.",
"← Retour": "← Back",
"J'ai compris, continuer →": "I understand, continue →",
"← Précédent": "← Previous",
"Suivant →": "Next →",
"↻ Nouveau questionnaire": "↻ New questionnaire",
"🖨️ Imprimer / PDF": "🖨️ Print / PDF",
"Rappel important :": "Important reminder:",
"Ce résultat est une orientation, pas un diagnostic. Présentez-le à votre médecin pour évaluation complète. SenGenoScope et son équipe déclinent toute responsabilité quant à l'usage qui pourrait être fait des résultats produits.": "This result is guidance, not a diagnosis. Show it to your doctor for a full assessment. SenGenoScope and its team accept no liability for any use made of the results.",
"SenGenoScope — Page introuvable": "SenGenoScope — Page not found",
"Page introuvable": "Page not found",
"La page que vous recherchez n'existe pas ou a été déplacée.": "The page you are looking for does not exist or has been moved.",
"Retour à la plateforme": "Back to the platform",
"Accueil": "Home",
"SenGenoScope — Erreur": "SenGenoScope — Error",
"Erreur serveur interne": "Internal server error",
"Quelque chose s'est mal passé": "Something went wrong",
"Notre équipe a été notifiée et travaille à résoudre le problème. Vos données sont en sécurité. Réessayez dans quelques instants.": "Our team has been notified and is working on the problem. Your data is safe. Please try again in a moment.",
"Se reconnecter": "Sign in again",
"Aucun clinicien disponible": "No clinician available",
"Aucun fichier envoyé": "No file sent",
"Aucun message": "No message",
"Aucun texte NGS fourni": "No NGS text provided",
"Aucune donnee CNV fournie.": "No CNV data provided.",
"Aucune donnee de fusion fournie.": "No fusion data provided.",
"Aucune donnee de signature fournie.": "No signature data provided.",
"Aucune réponse obtenue": "No response received",
"Cle API manquante": "API key missing",
"Cle API manquante.": "API key missing.",
"Clé API manquante.": "API key missing.",
"Clinicien non trouvé": "Clinician not found",
"Clé API invalide": "Invalid API key",
"Clé API manquante. Configurez votre clé via le bouton Clé API.": "API key missing. Set up your key with the API Key button.",
"Consultation insuffisante": "Insufficient consultation",
"Contenu VCF manquant": "VCF content missing",
"Description du cas requise": "Case description required",
"Deux variants requis": "Two variants required",
"Donnees CNV manquantes.": "CNV data missing.",
"Données du variant manquantes": "Variant data missing",
"Effectuez d'abord une recherche PubMed": "Run a PubMed search first",
"Email requis": "Email required",
"Gène requis": "Gene required",
"HGVS manquant": "HGVS missing",
"HPO IDs manquants": "HPO IDs missing",
"Les deux images sont requises.": "Both images are required.",
"Message vide": "Empty message",
"Nom de fichier vide": "Empty file name",
"Nom requis": "Name required",
"Non authentifie": "Not authenticated",
"Non authentifié": "Not authenticated",
"Non autorisé": "Not authorised",
"Patient non trouve": "Patient not found",
"Patient non trouvé": "Patient not found",
"Profil genomique manquant.": "Genomic profile missing.",
"✅ Clé API": "✅ API key",
"⚙️ Clé API": "⚙️ API key",
"🔑 Clé API": "🔑 API key",
"Clé API": "API key",
"Clé API valide — modules IA activés": "Valid API key — AI modules enabled",
"Contenu clinique validé par Dr Moustapha Gassama, MD-PhD (génétique médicale, oncologie clinique). Basé sur CDC Recommendations 2023 (MMWR 72:1-25), OMS Guidelines 2024, AASLD 2018, EASL 2017.": "Clinical content validated by Dr Moustapha Gassama, MD-PhD (medical genetics, clinical oncology). Based on CDC Recommendations 2023 (MMWR 72:1-25), WHO Guidelines 2024, AASLD 2018, EASL 2017.",
"SenGenoScope utilise Claude (Anthropic) pour les analyses IA. Chaque utilisateur utilise sa propre clé API — vos données ne transitent jamais par nos serveurs.": "SenGenoScope uses Claude (Anthropic) for AI analyses. Each user uses their own API key — your data never passes through our servers.",
"Supprimer ce dossier et toutes ses analyses ? Cette action est irréversible.": "Delete this record and all its analyses? This cannot be undone.",
"SenGenoScope est une plateforme clinique intégrée d'oncogénomique et d'oncopharmacogénomique, conçue pour accompagner les cliniciens, oncogénéticiens et chercheurs dans l'interprétation clinique des données génomiques complexes. Développée avec un focus particulier sur les populations africaines et sénégalaises, elle intègre 21 modules spécialisés couvrant l'ensemble du workflow de médecine génomique de précision : classification des variants selon les critères ACMG/AMP 2015, interprétation des rapports NGS en langage clinique, analyse des CNV, fusions géniques et signatures mutationnelles COSMIC, calcul du score HRD (LOH·TAI·LST) pour l'éligibilité aux inhibiteurs PARP, évaluation des risques héréditaires de cancer (BRCA1/2, Lynch, TP53, RB1…), calcul des scores polygéniques (PRS) pour 5 types de cancers, et annotation multi-bases simultanée (PubMed, ClinVar, gnomAD v4, OMIM, COSMIC, ClinicalTrials.gov). Le module de pharmacogénomique IA analyse les implications thérapeutiques des variants selon les guidelines CPIC/DPWG/FDA. Le comparateur thérapeutique IA synthétise les options de traitement avec niveaux de preuve ESMO/NCCN. La corrélation morphologie–génétique intègre l'analyse d'images histologiques par IA pour les cancers du sein, de la prostate et les tumeurs pédiatriques. Le Tumeur Board IA génère automatiquement des synthèses multi-omiques structurées pour la Réunion de Concertation Pluridisciplinaire (RCP). L'ensemble est propulsé par l'intelligence artificielle Claude (Anthropic), permettant une analyse contextuelle profonde, une synthèse automatisée de la littérature scientifique et la génération de rapports cliniques structurés prêts à l'emploi.": "SenGenoScope is an integrated clinical oncogenomics and onco-pharmacogenomics platform designed to support clinicians, cancer geneticists and researchers in the clinical interpretation of complex genomic data. Built with a particular focus on African and Senegalese populations, it brings together 21 specialised modules covering the whole precision genomic medicine workflow: variant classification according to ACMG/AMP 2015 criteria, interpretation of NGS reports in clinical language, analysis of CNVs, gene fusions and COSMIC mutational signatures, HRD score calculation (LOH·TAI·LST) for PARP inhibitor eligibility, hereditary cancer risk assessment (BRCA1/2, Lynch, TP53, RB1…), polygenic risk scores (PRS) for 5 cancer types, and simultaneous multi-database annotation (PubMed, ClinVar, gnomAD v4, OMIM, COSMIC, ClinicalTrials.gov). The AI pharmacogenomics module analyses the therapeutic implications of variants according to CPIC/DPWG/FDA guidelines. The AI therapy comparator summarises treatment options with ESMO/NCCN levels of evidence. Morphology–genetics correlation adds AI analysis of histology images for breast and prostate cancers and paediatric tumours. The AI Tumour Board automatically generates structured multi-omic summaries for the Multidisciplinary Tumour Board. Everything is powered by Claude (Anthropic) AI, enabling deep contextual analysis, automated literature synthesis and ready-to-use structured clinical reports."
};
  function T(x) { var t = tr(x); return t === null ? x : t; }
  var RULES = [
    [/^(\d+) ans$/, function (m, n) { return n + ' y/o'; }],
    [/^Créé le (.+)$/, function (m, d) { return 'Created on ' + d; }],
    [/^(.+) — Stade (.+)$/, function (m, a, b) { return T(a) + ' — Stage ' + b; }],
    [/^Contexte: (.+)$/, function (m, a) { return 'Context: ' + a; }],
    [/^Erreur: (.+)$/, function (m, a) { return 'Error: ' + T(a); }],
    [/^Erreur réseau: (.+)$/, function (m, a) { return 'Network error: ' + a; }],
    [/^Patient (.+) défini comme actif\. Les prochaines analyses seront sauvegardées dans ce dossier\.$/, function (m, a) { return 'Patient ' + a + ' set as active. Upcoming analyses will be saved to this record.'; }]
  ];
  var SKIP = { SCRIPT: 1, STYLE: 1, NOSCRIPT: 1, TEXTAREA: 1, CODE: 1, PRE: 1 };
  var ATTRS = ['placeholder', 'title', 'aria-label'];
  var origText = new WeakMap();
  var busy = false;

  function lang() { try { return localStorage.getItem('sgs_lang') || 'en'; } catch (e) { return 'en'; } }

  function tr(s) {
    var k = s.replace(/\s+/g, ' ').trim();
    if (!k) return null;
    if (Object.prototype.hasOwnProperty.call(DICT, k)) return DICT[k];
    for (var i = 0; i < RULES.length; i++) {
      var r = RULES[i];
      if (r[0].test(k)) return k.replace(r[0], r[1]);
    }
    return null;
  }

  function skipNode(el) {
    for (var p = el; p && p.nodeType === 1; p = p.parentNode) {
      if (SKIP[p.tagName]) return true;
      if (p.hasAttribute('data-no-i18n')) return true;
      if (p.isContentEditable) return true;
      if (p.hasAttribute('data-en') && p.tagName !== 'BUTTON') return true;
    }
    return false;
  }

  function doText(node, l) {
    if (!node.parentNode || skipNode(node.parentNode)) return;
    var cur = node.nodeValue;
    var o = origText.get(node);
    if (l === 'en') {
      if (o !== undefined && cur === o.en) return;
      var fr = (o !== undefined && cur === o.en) ? o.fr : cur;
      var t = tr(fr);
      if (t !== null && t !== fr.trim()) {
        var lead = fr.match(/^\s*/)[0], trail = fr.match(/\s*$/)[0];
        var en = lead + t + trail;
        origText.set(node, { fr: fr, en: en });
        node.nodeValue = en;
      }
    } else if (o !== undefined && cur === o.en) {
      node.nodeValue = o.fr;
    }
  }

  function doAttrs(el, l) {
    if (el.parentNode && el.parentNode.nodeType === 1 && skipNode(el.parentNode)) return;
    for (var i = 0; i < ATTRS.length; i++) {
      var a = ATTRS[i];
      if (!el.hasAttribute(a)) continue;
      var key = 'data-i18n-' + a;
      var cur = el.getAttribute(a);
      if (l === 'en') {
        var fr = el.hasAttribute(key) && cur === el.getAttribute(key + '-en') ? el.getAttribute(key) : cur;
        var t = tr(fr);
        if (t !== null) {
          el.setAttribute(key, fr); el.setAttribute(key + '-en', t);
          if (cur !== t) el.setAttribute(a, t);
        }
      } else if (el.hasAttribute(key) && cur === el.getAttribute(key + '-en')) {
        el.setAttribute(a, el.getAttribute(key));
      }
    }
  }

  // Boutons qui portent eux-mêmes data-fr / data-en (le setLang d'origine les ignore)
  function doDataButtons(root, l) {
    var list = root.querySelectorAll ? root.querySelectorAll('button[data-en]') : [];
    for (var i = 0; i < list.length; i++) {
      var b = list[i];
      if (b.children.length) continue;
      var v = b.getAttribute(l === 'en' ? 'data-en' : 'data-fr');
      if (v !== null && b.textContent !== v) b.textContent = v;
    }
  }

  function apply(root, l) {
    if (!root) return;
    busy = true;
    try {
      if (root.nodeType === 3) { doText(root, l); return; }
      if (root.nodeType !== 1 && root.nodeType !== 9) return;
      var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null);
      var n; while ((n = walker.nextNode())) doText(n, l);
      if (root.nodeType === 1) doAttrs(root, l);
      var els = root.querySelectorAll ? root.querySelectorAll('[placeholder],[title],[aria-label]') : [];
      for (var i = 0; i < els.length; i++) doAttrs(els[i], l);
      doDataButtons(root, l);
    } finally { busy = false; }
  }

  function applyAll() {
    var l = lang();
    document.documentElement.lang = l;
    var root = document.documentElement;
    if (!root.hasAttribute('data-title-fr')) root.setAttribute('data-title-fr', document.title);
    var tfr = root.getAttribute('data-title-fr');
    document.title = l === 'en' ? T(tfr) : tfr;
    apply(document.body, l);
    paintToggle();
  }

  // Messages des boîtes alert / confirm
  var _alert = window.alert, _confirm = window.confirm;
  function trMsg(m) { if (lang() !== 'en' || typeof m !== 'string') return m; var t = tr(m); return t === null ? m : t; }
  window.alert = function (m) { return _alert.call(window, trMsg(m)); };
  window.confirm = function (m) { return _confirm.call(window, trMsg(m)); };

  // Bouton EN | FR
  function paintToggle() {
    var l = lang();
    var bs = document.querySelectorAll('[data-sgs-lang]');
    for (var i = 0; i < bs.length; i++) {
      var on = bs[i].getAttribute('data-sgs-lang') === l;
      bs[i].style.background = on ? '#0d9488' : 'transparent';
      bs[i].style.color = on ? '#fff' : '#475569';
      bs[i].setAttribute('aria-pressed', on ? 'true' : 'false');
    }
  }
  function makeToggle() {
    if (document.getElementById('sgs-lang-toggle')) return;
    var wrap = document.createElement('div');
    wrap.id = 'sgs-lang-toggle';
    wrap.setAttribute('data-no-i18n', '');
    wrap.setAttribute('role', 'group');
    wrap.setAttribute('aria-label', 'Language');
    wrap.style.cssText = 'display:inline-flex;border:1px solid #cbd5e1;border-radius:20px;overflow:hidden;background:#fff;font:600 11px/1 -apple-system,BlinkMacSystemFont,Segoe UI,sans-serif;vertical-align:middle;margin:0 6px';
    ['en', 'fr'].forEach(function (code) {
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = code.toUpperCase();
      b.setAttribute('data-sgs-lang', code);
      b.title = code === 'en' ? 'English' : 'Français';
      b.style.cssText = 'border:0;padding:6px 10px;cursor:pointer;font:inherit';
      b.onclick = function () { window.sgsSetLang(code); };
      wrap.appendChild(b);
    });
    var host = document.querySelector('[data-sgs-lang-host]') || document.querySelector('.tr2') || document.querySelector('.topbar');
    if (host) {
      var before = document.getElementById('themeToggleBtn');
      if (before && before.parentNode === host) host.insertBefore(wrap, before); else host.appendChild(wrap);
    } else {
      wrap.style.position = 'fixed'; wrap.style.right = '14px'; wrap.style.bottom = '14px'; wrap.style.zIndex = '9999';
      wrap.style.boxShadow = '0 2px 8px rgba(0,0,0,.15)';
      document.body.appendChild(wrap);
    }
  }

  window.sgsSetLang = function (l) {
    try { localStorage.setItem('sgs_lang', l); } catch (e) {}
    if (typeof window.__sgsOrigSetLang === 'function') window.__sgsOrigSetLang(l);
    applyAll();
  };
  window.sgsLang = lang;
  window.sgsT = function (s) { return lang() === 'en' ? (tr(s) || s) : s; };

  function init() {
    // Brancher le setLang déjà présent dans la plateforme
    if (typeof window.setLang === 'function' && !window.__sgsOrigSetLang) {
      window.__sgsOrigSetLang = window.setLang;
      window.setLang = function (l) { window.sgsSetLang(l); };
    }
    makeToggle();
    applyAll();
    new MutationObserver(function (muts) {
      if (busy) return;
      var l = lang();
      if (l !== 'en') return;
      for (var i = 0; i < muts.length; i++) {
        var m = muts[i];
        if (m.type === 'characterData') apply(m.target, l);
        else if (m.type === 'attributes') doAttrs(m.target, l);
        else for (var j = 0; j < m.addedNodes.length; j++) apply(m.addedNodes[j], l);
      }
    }).observe(document.body, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ATTRS });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
