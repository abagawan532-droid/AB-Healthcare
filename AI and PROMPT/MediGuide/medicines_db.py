"""
MediGuide Comprehensive Medicines & Tablets Reference Database
Covers 55+ commonly referenced tablets, capsules, inhalers, sachets, and topicals
across 10 therapeutic categories.

Safety & Compliance:
- References trusted public standards (WHO Model List of Essential Medicines, CDSCO, NHP India).
- Clearly marks Prescription-Only (Rx) vs OTC / Pharmacist-Guided medicines.
- NEVER provides personalized prescriptions or dosage instructions.
"""

from __future__ import annotations

from typing import Any, Dict, List

MEDICINE_CATEGORIES: List[str] = [
    "Pain, Fever & Inflammation",
    "Allergy, Cold & Cough",
    "Acidity, Ulcer & Digestion",
    "Antibiotics & Antiparasitics (Rx)",
    "Diabetes Care (Rx)",
    "Blood Pressure, Heart & Cholesterol (Rx)",
    "Respiratory & Thyroid (Rx)",
    "Vitamins, Minerals & Hydration",
    "Skin, Eye & Topical Care",
    "Gout & Migraine (Rx)",
]


def _med(
    med_id: str,
    name: str,
    brands: List[str],
    category: str,
    form: str,
    rx_status: str,
    uses: str,
    precautions: List[str],
    side_effects: List[str],
    reference: str = "WHO Model List of Essential Medicines / CDSCO",
) -> Dict[str, Any]:
    return {
        "id": med_id,
        "name": name,
        "common_brands": brands,
        "category": category,
        "dosage_form": form,
        "rx_status": rx_status,
        "uses": uses,
        "precautions": precautions,
        "side_effects": side_effects,
        "reference": reference,
    }


MEDICINE_DB: List[Dict[str, Any]] = [
    # -----------------------------------------------------------------------
    # 1. Pain, Fever & Inflammation
    # -----------------------------------------------------------------------
    _med(
        "paracetamol",
        "Paracetamol (Acetaminophen)",
        ["Crocin", "Dolo", "Calpol", "Tylenol"],
        "Pain, Fever & Inflammation",
        "Tablet / Syrup",
        "OTC / Doctor-Guided",
        "Commonly used to relieve mild-to-moderate pain (headache, toothache, body ache) and reduce fever.",
        [
            "Do NOT exceed safe daily limits; excessive amounts can cause severe liver injury.",
            "Check labels of combination cold/flu tablets so you do not accidentally take extra paracetamol.",
            "Consult a doctor before use if you have liver disease or consume alcohol regularly.",
        ],
        ["Generally well-tolerated at standard amounts", "Rare allergic skin rash", "Nausea (uncommon)"],
    ),
    _med(
        "ibuprofen",
        "Ibuprofen",
        ["Brufen", "Advil", "Motrin", "Combiflam (with Paracetamol)"],
        "Pain, Fever & Inflammation",
        "Tablet / Suspension",
        "OTC / Doctor-Guided",
        "NSAID used to reduce inflammation, swelling, muscle/joint pain, menstrual cramps, dental pain, and fever.",
        [
            "Take with food or milk to minimize stomach irritation.",
            "Avoid or ask a doctor if you have stomach ulcers, kidney disease, heart disease, dengue fever (bleeding risk), or late pregnancy.",
            "Do not combine with other NSAID tablets (like diclofenac or naproxen).",
        ],
        ["Stomach upset, heartburn, or nausea", "Dizziness", "Stomach bleeding or kidney strain with prolonged unsupervised use"],
    ),
    _med(
        "diclofenac",
        "Diclofenac",
        ["Voveran", "Diclomol (combination)", "Voltaren"],
        "Pain, Fever & Inflammation",
        "Tablet / Topical Gel",
        "Prescription-Only (Rx) Oral / OTC Gel",
        "Potent NSAID used for joint pain, arthritis flares, sprains, and acute musculoskeletal inflammation.",
        [
            "Oral tablets require medical supervision due to stomach ulcer, kidney, and cardiovascular risks.",
            "Topical gel has lower systemic absorption than oral tablets, but avoid applying to broken skin.",
        ],
        ["Stomach pain or acidity", "Nausea", "Elevated blood pressure or kidney strain with frequent oral use"],
    ),
    _med(
        "aceclofenac",
        "Aceclofenac",
        ["Zerodol", "Hifenac", "Aceclo"],
        "Pain, Fever & Inflammation",
        "Tablet",
        "Prescription-Only (Rx)",
        "Prescription NSAID used for osteoarthritis, rheumatoid arthritis, dental pain, and backache.",
        [
            "Take after food and only for the duration advised by a physician.",
            "Avoid in active peptic ulcer, severe kidney/liver disease, or pregnancy.",
        ],
        ["Heartburn or indigestion", "Dizziness", "Mild nausea"],
        "CDSCO / NHP India Clinical Reference",
    ),
    _med(
        "naproxen",
        "Naproxen",
        ["Naprosyn", "Aleve"],
        "Pain, Fever & Inflammation",
        "Tablet",
        "Prescription-Only (Rx)",
        "Longer-acting NSAID used for arthritis, gout flares, menstrual cramps, and musculoskeletal pain.",
        [
            "Use with caution in gastritis, high blood pressure, kidney impairment, or older adults.",
            "Never mix with other NSAIDs or blood thinners without doctor approval.",
        ],
        ["Stomach discomfort or heartburn", "Headache or drowsiness"],
    ),
    _med(
        "mefenamic_acid",
        "Mefenamic Acid",
        ["Meftal", "Meftal-Spas (combination)", "Ponstan"],
        "Pain, Fever & Inflammation",
        "Tablet / Suspension",
        "Prescription-Only (Rx)",
        "NSAID commonly prescribed for menstrual cramps (dysmenorrhea) and short-term mild-to-moderate pain.",
        [
            "Use only for short courses as directed by a doctor; avoid in kidney disease, ulcers, or dengue.",
            "Take with meals to reduce stomach irritation.",
        ],
        ["Stomach upset or diarrhea", "Dizziness or mild rash"],
        "CDSCO India Reference",
    ),

    # -----------------------------------------------------------------------
    # 2. Allergy, Cold & Cough
    # -----------------------------------------------------------------------
    _med(
        "cetirizine",
        "Cetirizine",
        ["Cetzine", "Okacet", "Zyrtec", "Alerid"],
        "Allergy, Cold & Cough",
        "Tablet / Syrup",
        "OTC / Pharmacist-Guided",
        "Second-generation antihistamine for sneezing, runny nose, itchy eyes, skin allergies, and hives.",
        [
            "Can cause mild drowsiness in some people — use caution when driving.",
            "Avoid alcohol and inform your doctor if you have kidney impairment.",
        ],
        ["Mild sleepiness or fatigue", "Dry mouth", "Mild headache"],
    ),
    _med(
        "levocetirizine",
        "Levocetirizine",
        ["Levocet", "Xyzal", "Teczine"],
        "Allergy, Cold & Cough",
        "Tablet / Syrup",
        "Prescription / Pharmacist-Guided",
        "Antihistamine used for allergic rhinitis (hay fever) and chronic hives (urticaria).",
        [
            "May cause drowsiness; avoid combining with sedatives or alcohol.",
            "Consult a doctor before use in severe kidney disease or pregnancy.",
        ],
        ["Drowsiness", "Dry mouth", "Mild fatigue"],
    ),
    _med(
        "fexofenadine",
        "Fexofenadine",
        ["Allegra", "Fexova"],
        "Allergy, Cold & Cough",
        "Tablet / Suspension",
        "OTC / Pharmacist-Guided",
        "Non-drowsy antihistamine for seasonal allergy symptoms (sneezing, itchy nose/eyes) and hives.",
        [
            "Take with plain water — fruit juices (orange, apple, grapefruit) can reduce absorption.",
            "Do not take simultaneously with aluminum/magnesium antacids.",
        ],
        ["Mild headache", "Occasional nausea"],
    ),
    _med(
        "loratadine",
        "Loratadine",
        ["Claritin", "Lorfast", "Alaspan"],
        "Allergy, Cold & Cough",
        "Tablet / Syrup",
        "OTC / Pharmacist-Guided",
        "Generally non-sedating antihistamine for allergic rhinitis and allergic skin itching.",
        [
            "Consult a doctor if you have liver disease or are pregnant/breastfeeding.",
        ],
        ["Mild headache", "Dry mouth (uncommon)"],
    ),
    _med(
        "montelukast",
        "Montelukast",
        ["Montair", "Singulair", "Montek"],
        "Allergy, Cold & Cough",
        "Tablet / Chewable",
        "Prescription-Only (Rx)",
        "Leukotriene receptor antagonist prescribed for asthma prevention and allergic rhinitis.",
        [
            "Not a rescue medicine for sudden asthma attacks — keep a rescue inhaler if prescribed.",
            "Report any unusual mood, sleep, or behavioral changes to your doctor promptly.",
        ],
        ["Headache", "Mild abdominal discomfort", "Rare mood/sleep changes"],
    ),
    _med(
        "ambroxol_guaifenesin",
        "Ambroxol / Guaifenesin",
        ["Mucolite", "Ambrodil", "Mucinac (Expectorant class)"],
        "Allergy, Cold & Cough",
        "Tablet / Syrup",
        "Pharmacist-Guided / Doctor-Advised",
        "Mucolytic/expectorant agents that help thin thick airway mucus in productive ('wet') coughs.",
        [
            "Drink plenty of water to help loosen mucus effectively.",
            "Consult a doctor before giving cough syrups to young children.",
        ],
        ["Mild nausea or stomach upset", "Mild skin rash (rare)"],
    ),
    _med(
        "dextromethorphan",
        "Dextromethorphan",
        ["Benadryl DR", "TusQ-DX", "Delsym"],
        "Allergy, Cold & Cough",
        "Syrup / Lozenge",
        "Pharmacist-Guided",
        "Cough suppressant used for temporary relief of dry, hacking coughs without phlegm.",
        [
            "Do NOT use for wet coughs producing mucus or in children under 4–6 years without doctor advice.",
            "Avoid combining with antidepressant MAOIs or SSRIs without checking with a pharmacist/doctor.",
        ],
        ["Mild drowsiness", "Dizziness or mild nausea"],
    ),

    # -----------------------------------------------------------------------
    # 3. Acidity, Ulcer & Digestion
    # -----------------------------------------------------------------------
    _med(
        "omeprazole",
        "Omeprazole",
        ["Omez", "Prilosec", "Ocid"],
        "Acidity, Ulcer & Digestion",
        "Capsule / Tablet",
        "OTC / Prescription (Rx)",
        "Proton pump inhibitor (PPI) reducing stomach acid for GERD, heartburn, gastritis, and ulcers.",
        [
            "Usually taken before breakfast/meals as advised.",
            "Long-term unsupervised use can reduce Vitamin B12 or magnesium levels.",
        ],
        ["Headache", "Mild abdominal gas or nausea", "Diarrhea or constipation"],
    ),
    _med(
        "pantoprazole",
        "Pantoprazole",
        ["Pan", "Pantocid", "Protonix"],
        "Acidity, Ulcer & Digestion",
        "Tablet",
        "Prescription-Only (Rx)",
        "PPI widely prescribed for acid reflux (GERD), erosive esophagitis, and preventing NSAID-related stomach ulcers.",
        [
            "Swallow delayed-release tablets whole; do not crush or chew.",
            "Seek medical evaluation if heartburn persists or swallowing becomes difficult.",
        ],
        ["Headache", "Mild nausea or diarrhea"],
    ),
    _med(
        "rabeprazole",
        "Rabeprazole",
        ["Razo", "Rablet", "Aciphex"],
        "Acidity, Ulcer & Digestion",
        "Tablet",
        "Prescription-Only (Rx)",
        "Proton pump inhibitor used for GERD, peptic ulcer disease, and H. pylori eradication regimens.",
        [
            "Follow physician duration; avoid unnecessary indefinite self-refills.",
        ],
        ["Mild headache", "Digestive upset"],
    ),
    _med(
        "famotidine",
        "Famotidine",
        ["Famocid", "Pepcid", "Topcid"],
        "Acidity, Ulcer & Digestion",
        "Tablet",
        "OTC / Doctor-Guided",
        "H2 receptor blocker that decreases stomach acid production for heartburn and indigestion.",
        [
            "Consult a doctor if you have kidney impairment (dose adjustments may be needed).",
        ],
        ["Mild headache", "Constipation or diarrhea"],
    ),
    _med(
        "antacid_gel",
        "Magnesium / Aluminum Hydroxide + Simethicone",
        ["Digene", "Gelusil", "Mylanta"],
        "Acidity, Ulcer & Digestion",
        "Chewable Tablet / Liquid",
        "OTC / Pharmacist-Guided",
        "Fast-acting antacid that neutralizes existing stomach acid and relieves gas/bloating.",
        [
            "Leave a 2-hour gap from other medicines (antibiotics, iron, thyroid pills) as antacids block their absorption.",
            "Avoid frequent use if you have kidney disease.",
        ],
        ["Chalky taste", "Mild constipation or loose stools"],
    ),
    _med(
        "ondansetron",
        "Ondansetron",
        ["Emeset", "Vomikind", "Zofran"],
        "Acidity, Ulcer & Digestion",
        "Tablet / Orally Disintegrating",
        "Prescription-Only (Rx)",
        "Antiemetic prescribed to control nausea and vomiting (e.g., gastroenteritis, post-operative nausea).",
        [
            "Requires physician advice; use cautiously if you have heart rhythm conditions (QT prolongation).",
            "Hydration with ORS remains essential alongside vomiting control.",
        ],
        ["Headache", "Constipation", "Mild fatigue"],
    ),
    _med(
        "domperidone",
        "Domperidone",
        ["Domstal", "Vomistop", "Motilium"],
        "Acidity, Ulcer & Digestion",
        "Tablet",
        "Prescription-Only (Rx)",
        "Prokinetic medicine prescribed short-term for nausea, bloating, and delayed stomach emptying.",
        [
            "Use strictly at the lowest effective course advised by a doctor; avoid in heart rhythm disorders.",
        ],
        ["Dry mouth", "Mild headache or abdominal cramps"],
    ),
    _med(
        "loperamide",
        "Loperamide",
        ["Imodium", "Eldoper", "Roko"],
        "Acidity, Ulcer & Digestion",
        "Capsule / Tablet",
        "Pharmacist-Guided",
        "Slows gut movement to reduce acute watery diarrhea in adults.",
        [
            "Do NOT use if there is high fever or blood/mucus in stool (seek a doctor instead).",
            "Not recommended for young children without medical supervision; ORS hydration is primary.",
        ],
        ["Constipation", "Mild abdominal cramping", "Dizziness"],
    ),
    _med(
        "ispaghula_lactulose",
        "Ispaghula Husk (Psyllium) / Lactulose",
        ["Isabgol", "Fybogel", "Duphalac"],
        "Acidity, Ulcer & Digestion",
        "Powder / Syrup",
        "OTC / Pharmacist-Guided",
        "Bulk-forming fiber (Ispaghula) or osmotic laxative (Lactulose) used to relieve constipation gently.",
        [
            "Always mix Ispaghula husk with a full glass of water and drink extra fluids through the day.",
            "Avoid laxatives if experiencing sudden severe abdominal pain or vomiting.",
        ],
        ["Temporary gas or bloating when starting fiber"],
    ),

    # -----------------------------------------------------------------------
    # 4. Antibiotics & Antiparasitics (Prescription-Only Rx)
    # -----------------------------------------------------------------------
    _med(
        "amoxicillin",
        "Amoxicillin",
        ["Mox", "Novamox", "Amoxil"],
        "Antibiotics & Antiparasitics (Rx)",
        "Capsule / Tablet / Suspension",
        "Prescription-Only (Rx)",
        "Penicillin antibiotic prescribed for bacterial ear, throat, sinus, chest, or urinary infections. Does NOT treat viral colds.",
        [
            "Never self-medicate with antibiotics; inform your doctor of any penicillin allergy.",
            "Finish the full prescribed course to prevent antibiotic resistance.",
        ],
        ["Mild diarrhea or nausea", "Skin rash (stop and seek care if allergic hives occur)"],
        "WHO AWaRe Access Antibiotic / CDSCO",
    ),
    _med(
        "amoxicillin_clavulanate",
        "Amoxicillin + Clavulanic Acid",
        ["Augmentin", "Moxikind-CV", "Clavam"],
        "Antibiotics & Antiparasitics (Rx)",
        "Tablet / Suspension",
        "Prescription-Only (Rx)",
        "Broad-spectrum beta-lactam antibiotic prescribed for resistant bacterial respiratory, sinus, skin, or dental infections.",
        [
            "Take at the start of a meal to reduce stomach upset.",
            "Avoid if you have penicillin allergy or past antibiotic-linked liver jaundice.",
        ],
        ["Diarrhea or loose stools", "Nausea", "Oral/vaginal thrush"],
    ),
    _med(
        "azithromycin",
        "Azithromycin",
        ["Azithral", "Azee", "Zithromax"],
        "Antibiotics & Antiparasitics (Rx)",
        "Tablet / Suspension",
        "Prescription-Only (Rx)",
        "Macrolide antibiotic prescribed for specific bacterial respiratory, ear, or skin infections. Ineffective for viral flu/colds.",
        [
            "Requires a valid prescription; inappropriate use fuels antibiotic resistance.",
            "Inform your doctor about heart rhythm issues or liver problems.",
        ],
        ["Stomach cramps, nausea, or diarrhea", "Mild headache"],
    ),
    _med(
        "ciprofloxacin",
        "Ciprofloxacin",
        ["Ciplox", "Cifran", "Cipro"],
        "Antibiotics & Antiparasitics (Rx)",
        "Tablet",
        "Prescription-Only (Rx)",
        "Fluoroquinolone antibiotic reserved for specific bacterial urinary, gastrointestinal, or systemic infections.",
        [
            "Avoid dairy/calcium/iron supplements within 2 hours of taking the tablet.",
            "Report tendon pain (Achilles heel), nerve tingling, or severe sun sensitivity immediately.",
        ],
        ["Nausea", "Dizziness", "Rare tendon inflammation"],
    ),
    _med(
        "cefixime",
        "Cefixime",
        ["Taxim-O", "Zifi", "Mahacef"],
        "Antibiotics & Antiparasitics (Rx)",
        "Tablet / Suspension",
        "Prescription-Only (Rx)",
        "Third-generation cephalosporin antibiotic prescribed for bacterial typhoid, urinary, or respiratory infections.",
        [
            "Inform your doctor if you are allergic to cephalosporins or penicillins.",
            "Complete the full prescribed duration.",
        ],
        ["Loose stools", "Mild stomach discomfort"],
    ),
    _med(
        "doxycycline",
        "Doxycycline",
        ["Doxy-1", "Doxt-SL", "Vibramycin"],
        "Antibiotics & Antiparasitics (Rx)",
        "Capsule / Tablet",
        "Prescription-Only (Rx)",
        "Tetracycline antibiotic prescribed for acne, respiratory infections, and vector-borne bacterial infections.",
        [
            "Swallow with plenty of water while sitting/standing upright and stay upright for 30 minutes to prevent throat irritation.",
            "Avoid during pregnancy and in young children; protect skin from strong sunburn.",
        ],
        ["Esophageal irritation if taken lying down", "Sun sensitivity", "Nausea"],
    ),
    _med(
        "metronidazole",
        "Metronidazole",
        ["Flagyl", "Metrogyl"],
        "Antibiotics & Antiparasitics (Rx)",
        "Tablet / Gel",
        "Prescription-Only (Rx)",
        "Antimicrobial prescribed for anaerobic bacterial and protozoal infections (such as amoebiasis, giardiasis, dental infections).",
        [
            "Strictly avoid alcohol during treatment and for 48 hours after finishing (causes severe nausea/flushing).",
        ],
        ["Metallic taste in mouth", "Nausea", "Darkened urine (harmless)"],
    ),
    _med(
        "nitrofurantoin",
        "Nitrofurantoin",
        ["Furadantin", "Niftas", "Macrobid"],
        "Antibiotics & Antiparasitics (Rx)",
        "Tablet / Capsule",
        "Prescription-Only (Rx)",
        "Urinary-tract-specific antibiotic commonly prescribed for uncomplicated bladder infections (UTIs).",
        [
            "Take with food to improve absorption and minimize nausea.",
            "Avoid in late pregnancy or significant kidney impairment.",
        ],
        ["Nausea", "Harmless brownish-yellow urine tint"],
    ),
    _med(
        "albendazole",
        "Albendazole",
        ["Zentel", "Bandy", "Albenza"],
        "Antibiotics & Antiparasitics (Rx)",
        "Chewable Tablet / Suspension",
        "Prescription / Public Health Deworming",
        "Antiparasitic medicine used to treat intestinal worm infections.",
        [
            "Avoid during pregnancy unless specifically directed by a physician.",
        ],
        ["Mild abdominal discomfort", "Temporary headache"],
    ),

    # -----------------------------------------------------------------------
    # 5. Diabetes Care (Rx)
    # -----------------------------------------------------------------------
    _med(
        "metformin",
        "Metformin",
        ["Glycomet", "Glucophage", "Obimet"],
        "Diabetes Care (Rx)",
        "Tablet / Extended-Release",
        "Prescription-Only (Rx)",
        "First-line oral antidiabetic tablet used with diet and exercise to manage Type 2 diabetes and prediabetes.",
        [
            "Requires regular monitoring of kidney function and HbA1c.",
            "Inform hospital staff before contrast dye scans or surgery.",
        ],
        ["Mild stomach upset or loose stools initially (often reduced with meals)", "Vitamin B12 reduction over long-term use"],
    ),
    _med(
        "glimepiride",
        "Glimepiride",
        ["Amaryl", "Glimestar", "Glimy"],
        "Diabetes Care (Rx)",
        "Tablet",
        "Prescription-Only (Rx)",
        "Sulfonylurea tablet prescribed to stimulate insulin release and lower blood glucose in Type 2 diabetes.",
        [
            "Do not skip meals after taking it, as low blood sugar (hypoglycemia) can occur.",
            "Learn to recognize low sugar signs (sweating, shakiness, dizziness).",
        ],
        ["Risk of low blood sugar (hypoglycemia)", "Mild weight gain"],
    ),
    _med(
        "sitagliptin",
        "Sitagliptin",
        ["Januvia", "Istavel", "Sitaglyn"],
        "Diabetes Care (Rx)",
        "Tablet",
        "Prescription-Only (Rx)",
        "DPP-4 inhibitor prescribed to help regulate blood sugar after meals with low risk of hypoglycemia alone.",
        [
            "Report severe persistent upper abdominal pain to your doctor.",
            "Kidney function determines appropriate physician-prescribed regimen.",
        ],
        ["Generally well-tolerated", "Mild nasal stuffiness or headache"],
    ),
    _med(
        "dapagliflozin_empagliflozin",
        "Dapagliflozin / Empagliflozin",
        ["Forxiga", "Jardiance", "Daplyn"],
        "Diabetes Care (Rx)",
        "Tablet",
        "Prescription-Only (Rx)",
        "SGLT2 inhibitors prescribed for Type 2 diabetes and also heart/kidney protection by helping kidneys excrete excess glucose.",
        [
            "Stay well-hydrated and maintain good genital hygiene to reduce yeast/UTI risk.",
            "Pause and contact your doctor if you develop severe illness, vomiting, or dehydration.",
        ],
        ["Increased urination", "Mild genital fungal infections or UTIs"],
    ),

    # -----------------------------------------------------------------------
    # 6. Blood Pressure, Heart & Cholesterol (Rx)
    # -----------------------------------------------------------------------
    _med(
        "amlodipine",
        "Amlodipine",
        ["Amlong", "Stamlo", "Norvasc"],
        "Blood Pressure, Heart & Cholesterol (Rx)",
        "Tablet",
        "Prescription-Only (Rx)",
        "Calcium channel blocker prescribed daily to lower high blood pressure and prevent angina chest pain.",
        [
            "Take consistently every day; never stop blood pressure tablets abruptly.",
            "Stand up slowly if feeling lightheaded.",
        ],
        ["Mild ankle/foot swelling", "Facial flushing or headache"],
    ),
    _med(
        "telmisartan",
        "Telmisartan",
        ["Telma", "Tazloc", "Micardis"],
        "Blood Pressure, Heart & Cholesterol (Rx)",
        "Tablet",
        "Prescription-Only (Rx)",
        "ARB blood pressure medicine that relaxes blood vessels and helps protect kidneys in diabetes/hypertension.",
        [
            "Strictly contraindicated in pregnancy.",
            "Monitor blood potassium and kidney function periodically as advised.",
        ],
        ["Mild dizziness", "Occasional fatigue"],
    ),
    _med(
        "losartan",
        "Losartan",
        ["Losacar", "Repace", "Cozaar"],
        "Blood Pressure, Heart & Cholesterol (Rx)",
        "Tablet",
        "Prescription-Only (Rx)",
        "ARB tablet prescribed for hypertension, diabetic kidney protection, and heart failure support.",
        [
            "Avoid during pregnancy and avoid excess potassium salt substitutes unless cleared by your doctor.",
        ],
        ["Dizziness", "Mild fatigue"],
    ),
    _med(
        "metoprolol_atenolol",
        "Metoprolol / Atenolol",
        ["Betaloc", "Metolar", "Aten"],
        "Blood Pressure, Heart & Cholesterol (Rx)",
        "Tablet",
        "Prescription-Only (Rx)",
        "Beta-blockers prescribed for high blood pressure, fast/irregular heart rate, angina, and migraine prevention.",
        [
            "NEVER stop a beta-blocker suddenly, as it can cause rebound high BP or chest pain.",
            "Inform your doctor if you have asthma or very slow heart rate.",
        ],
        ["Fatigue or cold hands/feet", "Slower pulse", "Dizziness"],
    ),
    _med(
        "atorvastatin",
        "Atorvastatin",
        ["Atorva", "Lipitor", "Tonact"],
        "Blood Pressure, Heart & Cholesterol (Rx)",
        "Tablet",
        "Prescription-Only (Rx)",
        "Statin tablet that lowers LDL ('bad') cholesterol and triglycerides to reduce heart attack and stroke risk.",
        [
            "Not recommended in pregnancy or breastfeeding.",
            "Report unexplained muscle pain or dark urine to your physician.",
        ],
        ["Mild muscle aches", "Mild digestive upset"],
    ),
    _med(
        "rosuvastatin",
        "Rosuvastatin",
        ["Rosuvas", "Crestor", "Rozavel"],
        "Blood Pressure, Heart & Cholesterol (Rx)",
        "Tablet",
        "Prescription-Only (Rx)",
        "Potent statin prescribed to lower elevated LDL cholesterol and prevent cardiovascular events.",
        [
            "Avoid during pregnancy; discuss any muscle tenderness with your doctor.",
        ],
        ["Mild muscle stiffness", "Headache or mild stomach upset"],
    ),
    _med(
        "aspirin_low_dose",
        "Low-Dose Aspirin",
        ["Ecosprin 75", "Loprin", "Disprin (analgesic use)"],
        "Blood Pressure, Heart & Cholesterol (Rx)",
        "Enteric-Coated Tablet",
        "Prescription / Doctor-Directed",
        "Antiplatelet medicine prescribed to prevent blood clots in patients with heart disease or prior stroke risk.",
        [
            "Do NOT start daily aspirin without a doctor's evaluation due to stomach bleeding risk.",
            "Avoid in children/teens with viral fever (Reye's syndrome risk) and avoid in dengue.",
        ],
        ["Stomach irritation or heartburn", "Easy bruising"],
    ),

    # -----------------------------------------------------------------------
    # 7. Respiratory & Thyroid (Rx)
    # -----------------------------------------------------------------------
    _med(
        "salbutamol",
        "Salbutamol (Albuterol)",
        ["Asthalin", "Ventolin"],
        "Respiratory & Thyroid (Rx)",
        "Inhaler / Nebulizer Solution",
        "Prescription-Only (Rx)",
        "Fast-acting bronchodilator that relaxes airway muscles during wheezing or asthma flare-ups.",
        [
            "Increasing reliance on a rescue inhaler means asthma needs physician review.",
            "Seek emergency care (108/112) if breathing fails to improve after rescue puffs.",
        ],
        ["Mild hand tremor", "Faster heartbeat (palpitations)"],
    ),
    _med(
        "budesonide",
        "Budesonide",
        ["Budecort", "Pulmicort", "Foracort (with Formoterol)"],
        "Respiratory & Thyroid (Rx)",
        "Inhaler / Nebulizer",
        "Prescription-Only (Rx)",
        "Inhaled corticosteroid controller medicine used daily to calm airway inflammation in asthma.",
        [
            "Rinse mouth and spit water out after every puff to prevent oral fungal thrush.",
            "Used for daily prevention, not sudden emergency attacks.",
        ],
        ["Hoarse voice", "Oral thrush if mouth is not rinsed"],
    ),
    _med(
        "levothyroxine",
        "Levothyroxine",
        ["Thyronorm", "Eltroxin", "Synthroid"],
        "Respiratory & Thyroid (Rx)",
        "Tablet",
        "Prescription-Only (Rx)",
        "Synthetic thyroid hormone prescribed daily for hypothyroidism (underactive thyroid).",
        [
            "Usually taken on an empty stomach with water; keep a 4-hour gap before calcium, iron, or antacids.",
            "Monitor TSH periodically as directed by your doctor.",
        ],
        ["Side effects mainly occur only if over-replaced (palpitations, sweating, tremor)"],
    ),
    _med(
        "carbimazole",
        "Carbimazole",
        ["Neo-Mercazole", "Thyrocab"],
        "Respiratory & Thyroid (Rx)",
        "Tablet",
        "Prescription-Only (Rx)",
        "Anti-thyroid tablet prescribed to reduce excess thyroid hormone production in hyperthyroidism.",
        [
            "Seek urgent medical check and WBC test if you develop sudden sore throat, mouth ulcers, or fever.",
        ],
        ["Mild rash or itching", "Joint aches"],
    ),

    # -----------------------------------------------------------------------
    # 8. Vitamins, Minerals & Hydration
    # -----------------------------------------------------------------------
    _med(
        "ors",
        "Oral Rehydration Salts (ORS)",
        ["Electral", "WHO-ORS", "Pedialyte"],
        "Vitamins, Minerals & Hydration",
        "Powder Sachet / Liquid",
        "OTC / Essential Hydration",
        "Standardized glucose-electrolyte formula replacing water and salts lost in diarrhea, vomiting, or heat exhaustion.",
        [
            "Dissolve in the exact volume of clean drinking water stated on the packet — do not boil after mixing.",
            "Discard unused solution after 24 hours.",
        ],
        ["Safe across ages when mixed accurately"],
        "WHO / UNICEF Standard Formula",
    ),
    _med(
        "iron_folic_acid",
        "Ferrous Sulfate / Ferrous Ascorbate + Folic Acid",
        ["Autrin", "Fefol", "Orofer-XT", "IFA Tablets"],
        "Vitamins, Minerals & Hydration",
        "Tablet / Syrup",
        "Doctor / Public Health Guided",
        "Replenishes iron stores and supports hemoglobin production in iron-deficiency anemia and pregnancy.",
        [
            "Avoid taking right alongside tea, coffee, milk, or calcium tablets (reduces iron absorption).",
            "Keep tablets safely out of reach of young children.",
        ],
        ["Dark/blackish stools (harmless and expected)", "Mild constipation or nausea"],
    ),
    _med(
        "vitamin_d3",
        "Vitamin D3 (Cholecalciferol)",
        ["D-Rise", "Uprise-D3", "Calcirol"],
        "Vitamins, Minerals & Hydration",
        "Capsule / Sachet / Drops",
        "OTC / Doctor-Guided",
        "Supports calcium absorption, bone strength, muscle function, and correction of Vitamin D deficiency.",
        [
            "Take with a meal containing a little healthy fat for better absorption.",
            "Avoid excessive mega-dosing without blood test guidance (excess Vitamin D can raise calcium dangerously).",
        ],
        ["Safe at appropriate levels; excess can cause nausea or high blood calcium"],
    ),
    _med(
        "methylcobalamin",
        "Vitamin B12 (Methylcobalamin / Cyanocobalamin)",
        ["Methycobal", "Nurokind", "Neurobion Forte (B-complex)"],
        "Vitamins, Minerals & Hydration",
        "Tablet / Sublingual",
        "OTC / Doctor-Guided",
        "Supports nerve health, energy metabolism, and red blood cell formation in Vitamin B12 deficiency.",
        [
            "Confirm deficiency with a blood test if experiencing persistent numbness/tingling or anemia.",
        ],
        ["Generally very safe; excess is excreted in urine"],
    ),
    _med(
        "calcium_vitd",
        "Calcium + Vitamin D3",
        ["Shelcal", "Calcimax", "Cipcal"],
        "Vitamins, Minerals & Hydration",
        "Tablet",
        "OTC / Doctor-Guided",
        "Supports bone density in osteoporosis, pregnancy, or low dietary calcium intake.",
        [
            "Do not take at the same hour as thyroid tablets, iron pills, or certain antibiotics.",
            "Consult a doctor if you have a history of kidney stones.",
        ],
        ["Mild constipation or bloating"],
    ),
    _med(
        "zinc_sulfate",
        "Zinc Sulfate / Multivitamin Zinc",
        ["Zincovit", "Zinconia"],
        "Vitamins, Minerals & Hydration",
        "Tablet / Syrup",
        "OTC / Doctor-Guided",
        "Supports immune recovery and shortens childhood diarrhea episodes alongside ORS (per WHO guidelines).",
        [
            "Taking zinc on an empty stomach can cause nausea — take after food.",
        ],
        ["Mild metallic taste or stomach queasiness if taken empty-stomach"],
    ),
    _med(
        "b_complex_vitc",
        "Vitamin B-Complex + Vitamin C",
        ["Becosules", "Supradyn", "Cobadex"],
        "Vitamins, Minerals & Hydration",
        "Capsule / Tablet",
        "OTC / Nutritional Support",
        "Supports general cellular energy, mouth ulcer healing, and dietary B-vitamin replenishment.",
        [
            "Supplements complement—not replace—balanced nutrition.",
        ],
        ["Bright yellow urine from riboflavin/Vitamin B2 (harmless)"],
    ),

    # -----------------------------------------------------------------------
    # 9. Skin, Eye & Topical Care
    # -----------------------------------------------------------------------
    _med(
        "clotrimazole_terbinafine",
        "Clotrimazole / Terbinafine (Topical Antifungal)",
        ["Candid", "Canesten", "Terbinaforce", "Tyza"],
        "Skin, Eye & Topical Care",
        "Cream / Dusting Powder",
        "OTC / Pharmacist-Guided",
        "Topical antifungal treatments for ringworm (tinea), athlete's foot, and fungal skin-fold infections.",
        [
            "Use plain antifungal cream—avoid mixed steroid-antifungal creams unless prescribed by a dermatologist.",
            "Continue applying for the full advised duration even after itching improves to prevent recurrence.",
        ],
        ["Mild temporary skin stinging or redness"],
    ),
    _med(
        "mupirocin",
        "Mupirocin",
        ["T-Bact", "Bactroban", "Mupimet"],
        "Skin, Eye & Topical Care",
        "Ointment",
        "Prescription-Only (Rx)",
        "Topical antibiotic ointment prescribed for localized bacterial skin infections such as impetigo or infected minor wounds.",
        [
            "For external skin use only; keep away from eyes.",
        ],
        ["Mild local burning or itching"],
    ),
    _med(
        "lubricating_eye_drops",
        "Carboxymethylcellulose (Artificial Tears)",
        ["Refresh Tears", "Tear Drops", "Systane"],
        "Skin, Eye & Topical Care",
        "Eye Drops",
        "OTC / Pharmacist-Guided",
        "Lubricates dry, tired, screen-strained, or mildly irritated eyes.",
        [
            "Do not touch the dropper tip to your eye or fingers; discard bottle 30 days after opening.",
            "Seek an eye doctor immediately if you have severe eye pain, vision loss, or thick pus.",
        ],
        ["Brief mild blurring for a few seconds after instilling"],
    ),

    # -----------------------------------------------------------------------
    # 10. Gout & Migraine (Rx)
    # -----------------------------------------------------------------------
    _med(
        "allopurinol",
        "Allopurinol",
        ["Zyloric", "Ciploric"],
        "Gout & Migraine (Rx)",
        "Tablet",
        "Prescription-Only (Rx)",
        "Long-term uric-acid-lowering tablet prescribed to prevent recurrent gout attacks and uric acid kidney stones.",
        [
            "Stay well-hydrated and NEVER ignore a new skin rash while starting allopurinol — stop and contact a doctor urgently if a rash appears.",
            "Used for prevention, not immediate relief of an acute gout pain flare.",
        ],
        ["Rare serious skin rash", "Mild stomach upset"],
    ),
    _med(
        "sumatriptan",
        "Sumatriptan",
        ["Suminat", "Imitrex", "Suminat-P"],
        "Gout & Migraine (Rx)",
        "Tablet / Nasal Spray",
        "Prescription-Only (Rx)",
        "Triptan medicine prescribed to stop moderate-to-severe migraine headaches at onset.",
        [
            "Avoid in uncontrolled high blood pressure, coronary artery disease, or prior stroke.",
            "Do not overuse frequent acute migraine tablets (risk of medication-overuse headache).",
        ],
        ["Temporary warmth, tingling, or chest/neck tightness", "Fatigue or dizziness"],
    ),
]
