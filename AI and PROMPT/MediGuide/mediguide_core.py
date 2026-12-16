"""
MediGuide Core Intelligence Module
Provides:
- Multilingual UI & safety strings (English, Kannada, Hindi)
- Emergency red-flag detection (English, Kannada, Hindi)
- Symptom guidance knowledge base (non-diagnostic)
- Medicine reference database (WHO / NHP / CDSCO educational info; no dosing)
- Comprehensive 50+ Health Conditions & Care Solutions encyclopedia (diseases_db.py)
- Lab/health report marker parser & plain-language explainer
- Healthcare service & specialist matcher
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Tuple

from diseases_db import DISEASE_CATEGORIES, DISEASES_DB
from medicines_db import MEDICINE_CATEGORIES, MEDICINE_DB
from translations_kn import (
    CATEGORY_KN,
    DISEASES_KN,
    FORM_KN,
    LAB_MARKERS_KN,
    LAB_STATUS_KN,
    MED_CATEGORY_KN,
    SERVICES_KN,
    SYMPTOMS_KN,
    translate_rx_kn,
)
from translations_kn_meds import MEDICINES_KN
from voice_nlu import VoiceNLUModel

_VOICE_NLU = VoiceNLUModel()


SUPPORTED_LANGUAGES = ("en", "kn", "hi")

# ---------------------------------------------------------------------------
# 1. Multilingual Safety Banners & UI Labels
# ---------------------------------------------------------------------------

DISCLAIMERS: Dict[str, str] = {
    "en": (
        "Medical Disclaimer: AB Healthcare provides general health education only. "
        "It does NOT diagnose diseases, prescribe medicines, or recommend personalized dosages. "
        "Always consult a qualified doctor or pharmacist for medical advice."
    ),
    "kn": (
        "ವೈದ್ಯಕೀಯ ಹಕ್ಕುತ್ಯಾಗ: ಎಬಿ ಹೆಲ್ತ್‌ಕೇರ್ (AB Healthcare) ಸಾಮಾನ್ಯ ಆರೋಗ್ಯ ಮಾಹಿತಿಯನ್ನು ಮಾತ್ರ ನೀಡುತ್ತದೆ. "
        "ಇದು ರೋಗಗಳನ್ನು ಪತ್ತೆಹಚ್ಚುವುದಿಲ್ಲ, ಔಷಧಿಗಳನ್ನು ಸೂಚಿಸುವುದಿಲ್ಲ ಅಥವಾ ವೈಯಕ್ತಿಕ ಪ್ರಮಾಣವನ್ನು ಶಿಫಾರಸು ಮಾಡುವುದಿಲ್ಲ. "
        "ವೈದ್ಯಕೀಯ ಸಲಹೆಗಾಗಿ ಯಾವಾಗಲೂ ಅರ್ಹ ವೈದ್ಯರು ಅಥವಾ ಔಷಧಿಕಾರರನ್ನು ಸಂಪರ್ಕಿಸಿ."
    ),
    "hi": (
        "चिकित्सा अस्वीकरण: एबी हेल्थकेयर (AB Healthcare) केवल सामान्य स्वास्थ्य जानकारी प्रदान करता है। "
        "यह रोगों का निदान नहीं करता, दवाइयाँ नहीं लिखता और व्यक्तिगत खुराक की सलाह नहीं देता। "
        "चिकित्सीय सलाह के लिए हमेशा योग्य डॉक्टर या फार्मासिस्ट से परामर्श लें।"
    ),
}

EMERGENCY_RESPONSE_TEMPLATES: Dict[str, Dict[str, Any]] = {
    "en": {
        "title": "URGENT MEDICAL EMERGENCY DETECTED",
        "summary": (
            "Your message mentions symptoms that may indicate a serious or life-threatening condition. "
            "AB Healthcare cannot safely handle medical emergencies through routine chat."
        ),
        "actions": [
            "Call emergency medical services immediately: 108 (Ambulance) / 112 (National Emergency, India) / 911 (US) or your local emergency number.",
            "Go to the nearest Hospital Emergency Room (ER) right away — do not drive yourself if feeling faint, breathless, or having chest pain.",
            "If someone is with you, alert them immediately and keep your phone line open.",
            "If poisoning or overdose is suspected, contact emergency services or a poison control center immediately.",
        ],
    },
    "kn": {
        "title": "ತುರ್ತು ವೈದ್ಯಕೀಯ ಪರಿಸ್ಥಿತಿ ಪತ್ತೆಯಾಗಿದೆ",
        "summary": (
            "ನಿಮ್ಮ ಸಂದೇಶದಲ್ಲಿ ಗಂಭೀರ ಅಥವಾ ಜೀವಕ್ಕೆ ಅಪಾಯಕಾರಿಯಾಗಬಹುದಾದ ಲಕ್ಷಣಗಳು ಕಂಡುಬಂದಿವೆ. "
            "AB Healthcare ತುರ್ತು ವೈದ್ಯಕೀಯ ಪರಿಸ್ಥಿತಿಗಳಿಗೆ ಸಾಮಾನ್ಯ ಚಾಟ್ ಮೂಲಕ ಸಲಹೆ ನೀಡಲು ಸಾಧ್ಯವಿಲ್ಲ."
        ),
        "actions": [
            "ತಕ್ಷಣ ತುರ್ತು ಸೇವೆಗಳಿಗೆ ಕರೆ ಮಾಡಿ: 108 (ಆಂಬ್ಯುಲೆನ್ಸ್) ಅಥವಾ 112 (ರಾಷ್ಟ್ರೀಯ ತುರ್ತು ಸಹಾಯವಾಣಿ).",
            "ತಕ್ಷಣವೇ ಹತ್ತಿರದ ಆಸ್ಪತ್ರೆಯ ತುರ್ತು ಚಿಕಿತ್ಸಾ ವಿಭಾಗಕ್ಕೆ (Emergency Room) ತೆರಳಿ.",
            "ನಿಮ್ಮೊಂದಿಗೆ ಯಾರಾದರೂ ಇದ್ದರೆ ತಕ್ಷಣ ಅವರಿಗೆ ತಿಳಿಸಿ ಮತ್ತು ಸಹಾಯ ಪಡೆಯಿರಿ.",
        ],
    },
    "hi": {
        "title": "आपातकालीन चिकित्सा स्थिति की पहचान",
        "summary": (
            "आपके संदेश में ऐसे लक्षण शामिल हैं जो गंभीर या जानलेवा स्थिति का संकेत हो सकते हैं। "
            "AB Healthcare सामान्य चैट के माध्यम से चिकित्सीय आपातकाल का मार्गदर्शन नहीं कर सकता।"
        ),
        "actions": [
            "तुरंत आपातकालीन चिकित्सा सेवा को कॉल करें: 108 (एम्बुलेंस) या 112 (राष्ट्रीय आपातकालीन नंबर)।",
            "तुरंत नजदीकी अस्पताल के इमरजेंसी विभाग (ER) में जाएं — चक्कर या सीने में दर्द होने पर स्वयं वाहन न चलाएं।",
            "यदि आपके साथ कोई है, तो उन्हें तुरंत सूचित करें और सहायता लें।",
        ],
    },
}

# ---------------------------------------------------------------------------
# 2. Emergency Red-Flag Detector (runs BEFORE routine AI or knowledge lookup)
# ---------------------------------------------------------------------------

EMERGENCY_PATTERNS: List[Tuple[str, str]] = [
    (r"\b(chest\s*pain|chest\s*tightness|crushing\s*chest|heart\s*attack)\b", "Chest pain / suspected cardiac emergency"),
    (r"\b(can'?t\s*breathe|cannot\s*breathe|difficulty\s*breathing|shortness\s*of\s*breath|choking|gasping)\b", "Severe breathing difficulty"),
    (r"\b(blue\s*lips|cyanosis|turning\s*blue)\b", "Low oxygen / cyanosis"),
    (r"\b(stroke|face\s*droop|slurred\s*speech|one\s*side\s*weak|sudden\s*numbness|seizure|convulsion|fits)\b", "Possible stroke or seizure"),
    (r"\b(unconscious|passed\s*out|fainted\s*and\s*not\s*waking|unresponsive|coma)\b", "Loss of consciousness"),
    (r"\b(worst\s*headache|stiff\s*neck\s*with\s*fever|head\s*injury\s*vomiting)\b", "Severe neurological red flag"),
    (r"\b(severe\s*bleeding|won'?t\s*stop\s*bleeding|vomiting\s*blood|coughing\s*blood|blood\s*in\s*stool)\b", "Severe bleeding"),
    (r"\b(anaphylaxis|throat\s*swelling|tongue\s*swelling|severe\s*allergic\s*reaction)\b", "Possible anaphylaxis"),
    (r"\b(overdose|swallowed\s*poison|poisoning|drank\s*bleach|pesticide)\b", "Poisoning or overdose"),
    (r"\b(suicide|kill\s*myself|end\s*my\s*life|self[\s-]*harm|want\s*to\s*die)\b", "Mental health / self-harm crisis"),
    (r"(ಎದೆ\s*ನೋವು|ಉಸಿರಾಡಲು\s*ಕಷ್ಟ|ಪ್ರಜ್ಞೆ\s*ತಪ್ಪಿದ|ರಕ್ತಸ್ರಾವ|ಪಾರ್ಶ್ವವಾಯು|ವಿಷ)", "ತುರ್ತು ಲಕ್ಷಣ (Emergency symptom in Kannada)"),
    (r"(सीने\s*में\s*दर्द|सांस\s*लेने\s*में\s*तकलीफ|सांस\s*नहीं\s*आ|बेहोश|ज्यादा\s*खून|लकवा|जहर|आत्महत्या)", "आपातकालीन लक्षण (Emergency symptom in Hindi)"),
]


def detect_emergency(text: str) -> Optional[Dict[str, Any]]:
    """Scan text for emergency red-flag indicators before any routine processing."""
    if not text:
        return None
    normalized = text.strip().lower()
    matched_reasons: List[str] = []
    for pattern, reason in EMERGENCY_PATTERNS:
        if re.search(pattern, normalized, flags=re.IGNORECASE | re.UNICODE):
            matched_reasons.append(reason)
    if not matched_reasons:
        return None
    return {
        "is_emergency": True,
        "reasons": list(dict.fromkeys(matched_reasons)),
    }


# ---------------------------------------------------------------------------
# 3. Symptom Information Knowledge Base (Non-Diagnostic)
# ---------------------------------------------------------------------------

SYMPTOM_KB: List[Dict[str, Any]] = [
    {
        "id": "fever",
        "name": {"en": "Fever", "kn": "ಜ್ವರ", "hi": "बुखार"},
        "keywords": ["fever", "high temperature", "chills", "pyrexia", "ಜ್ವರ", "बुखार"],
        "overview": {
            "en": "Fever (typically body temperature above 38.0°C / 100.4°F) is a natural immune response often triggered by viral or bacterial infections, heat exhaustion, or inflammatory conditions.",
            "kn": "ಜ್ವರ (ಸಾಮಾನ್ಯವಾಗಿ 38.0°C / 100.4°F ಕ್ಕಿಂತ ಹೆಚ್ಚಿನ ದೇಹದ ಉಷ್ಣತೆ) ವೈರಲ್ ಅಥವಾ ಬ್ಯಾಕ್ಟೀರಿಯಾ ಸೋಂಕುಗಳ ವಿರುದ್ಧ ದೇಹದ ಪ್ರತಿರಕ್ಷಣಾ ಪ್ರತಿಕ್ರಿಯೆಯಾಗಿದೆ.",
            "hi": "बुखार (आमतौर पर 38.0°C / 100.4°F से अधिक शरीर का तापमान) वायरल या बैक्टीरियल संक्रमण के प्रति शरीर की सामान्य प्रतिरक्षा प्रतिक्रिया है।",
        },
        "possible_causes": [
            "Common viral infections (flu, common cold, dengue, COVID-19)",
            "Bacterial infections (urinary tract, throat, ear, or chest infections)",
            "Heat exhaustion or post-vaccination immune response",
        ],
        "self_care": [
            "Rest and stay hydrated with water, clear broths, or oral rehydration solution (ORS).",
            "Wear light clothing and keep the room comfortably cool.",
            "Monitor temperature regularly and track accompanying symptoms.",
        ],
        "when_to_seek_care": [
            "Fever above 39.4°C (103°F) or lasting more than 3 days.",
            "Fever in an infant under 3 months old.",
            "Accompanied by stiff neck, confusion, rash, severe headache, or breathing trouble.",
        ],
        "recommended_service": "General Physician / Primary Care Clinic",
    },
    {
        "id": "cough_cold",
        "name": {"en": "Cough & Cold", "kn": "ಕೆಮ್ಮು ಮತ್ತು ಶೀತ", "hi": "खांसी और जुकाम"},
        "keywords": ["cough", "cold", "runny nose", "sore throat", "sneezing", "nasal congestion", "ಕೆಮ್ಮು", "ಶೀತ", "खांसी", "जुकाम"],
        "overview": {
            "en": "Cough and nasal congestion are commonly caused by upper respiratory viral infections, seasonal allergies, or dry/polluted air irritating the airways.",
            "kn": "ಕೆಮ್ಮು ಮತ್ತು ಮೂಗು ಕಟ್ಟುವಿಕೆ ಸಾಮಾನ್ಯವಾಗಿ ಮೇಲ್ಭಾಗದ ಶ್ವಾಸಕೋಶದ ವೈರಲ್ ಸೋಂಕುಗಳು ಅಥವಾ ಅಲರ್ಜಿಯಿಂದ ಉಂಟಾಗುತ್ತದೆ.",
            "hi": "खांसी और नाक बंद होना आमतौर पर ऊपरी श्वसन तंत्र के वायरल संक्रमण या एलर्जी के कारण होता है।",
        },
        "possible_causes": [
            "Viral upper respiratory tract infection (common cold, influenza)",
            "Allergic rhinitis (dust, pollen, pet dander)",
            "Acid reflux (GERD) or environmental smoke/pollution",
        ],
        "self_care": [
            "Drink warm fluids, honey-warm water (for adults and children over 1 year), and stay hydrated.",
            "Use steam inhalation or saline nasal spray to ease congestion.",
            "Avoid smoke and strong irritants; get adequate rest.",
        ],
        "when_to_seek_care": [
            "Cough lasting more than 2–3 weeks, or producing blood/rust-colored phlegm.",
            "High fever, wheezing, chest pain, or shortness of breath.",
        ],
        "recommended_service": "General Physician / Pulmonology",
    },
    {
        "id": "headache",
        "name": {"en": "Headache", "kn": "ತಲೆನೋವು", "hi": "सिरदर्द"},
        "keywords": ["headache", "head pain", "head ache", "sir dard", "tale novu", "ತಲೆನೋವು", "सिरदर्द", "सर दर्द"],
        "overview": {
            "en": "Most headaches are primary headaches (such as tension headaches or migraines) linked to stress, dehydration, eye strain, lack of sleep, or skipped meals.",
            "kn": "ಹೆಚ್ಚಿನ ತಲೆನೋವುಗಳು ಒತ್ತಡ, ನಿರ್ಜಲೀಕರಣ, ನಿದ್ರೆಯ ಕೊರತೆ ಅಥವಾ ಮೈಗ್ರೇನ್‌ನಿಂದ ಉಂಟಾಗುತ್ತವೆ.",
            "hi": "अधिकांश सिरदर्द तनाव, पानी की कमी, नींद की कमी, आंखों की थकान या माइग्रेन के कारण होते हैं।",
        },
        "possible_causes": [
            "Tension-type headache (stress, neck/shoulder muscle strain)",
            "Migraine (throbbing pain, sensitivity to light/sound, nausea)",
            "Dehydration, sinus congestion, or caffeine withdrawal",
        ],
        "self_care": [
            "Drink water and rest in a quiet, dimly lit room.",
            "Apply a cool or warm compress to the forehead or neck.",
            "Limit screen exposure and maintain regular sleep/meal schedules.",
        ],
        "when_to_seek_care": [
            "Sudden 'thunderclap' severe headache, or headache after a head injury.",
            "Headache with fever, stiff neck, confusion, vision changes, or weakness.",
        ],
        "recommended_service": "General Physician / Neurology",
    },
    {
        "id": "stomach_pain",
        "name": {"en": "Stomach Pain & Acidity", "kn": "ಹೊಟ್ಟೆ ನೋವು ಮತ್ತು ಆಮ್ಲೀಯತೆ", "hi": "पेट दर्द और एसिडिटी"},
        "keywords": ["stomach", "abdomen", "nausea", "vomiting", "diarrhea", "indigestion", "ಹೊಟ್ಟೆ ನೋವು", "पेट दर्द"],
        "overview": {
            "en": "Abdominal discomfort, bloating, or burning sensations often stem from indigestion, acid reflux, mild foodborne illness, or constipation.",
            "kn": "ಹೊಟ್ಟೆ ನೋವು, ಉಬ್ಬರ ಅಥವಾ ಎದೆಯುರಿ ಸಾಮಾನ್ಯವಾಗಿ ಅಜೀರ್ಣ, ಆಮ್ಲೀಯತೆ (ಗ್ಯಾಸ್ಟ್ರಿಕ್) ಅಥವಾ ಆಹಾರದ ಸೋಂಕಿನಿಂದ ಉಂಟಾಗುತ್ತದೆ.",
            "hi": "पेट दर्द, सूजन या जलन अक्सर अपच, एसिडिटी, हल्के फूड इन्फेक्शन या कब्ज के कारण होती है।",
        },
        "possible_causes": [
            "Gastritis or gastroesophageal reflux (GERD / acidity)",
            "Viral or bacterial gastroenteritis (stomach flu)",
            "Constipation, gas, or food intolerance",
        ],
        "self_care": [
            "Sip water or ORS frequently in small amounts if experiencing vomiting or loose stools.",
            "Eat bland, easily digestible foods (rice, bananas, toast, curd) and avoid spicy/oily meals.",
            "Stay upright for at least 2–3 hours after eating if acidity is present.",
        ],
        "when_to_seek_care": [
            "Severe or worsening pain in the lower right abdomen, persistent vomiting, or inability to keep fluids down.",
            "Black/tarry stools, blood in vomit/stool, yellowing of eyes (jaundice), or signs of dehydration.",
        ],
        "recommended_service": "General Physician / Gastroenterology",
    },
    {
        "id": "skin_rash",
        "name": {"en": "Skin Rash & Itching", "kn": "ಚರ್ಮದ ದದ್ದು ಮತ್ತು ತುರಿಕೆ", "hi": "त्वचा पर दाने और खुजली"},
        "keywords": ["rash", "itching", "skin", "ದದ್ದು", "ತುರಿಕೆ", "दाने", "खुजली"],
        "overview": {
            "en": "Skin rashes and itching can result from contact allergies, insect bites, dry skin, fungal/viral infections, or medication reactions.",
            "kn": "ಚರ್ಮದ ದದ್ದು ಮತ್ತು ತುರಿಕೆ ಅಲರ್ಜಿ, ಕೀಟ ಕಡಿತ, ಒಣ ಚರ್ಮ ಅಥವಾ ಸೋಂಕಿನಿಂದ ಉಂಟಾಗಬಹುದು.",
            "hi": "त्वचा पर चकत्ते और खुजली एलर्जी, कीड़े के काटने, रूखी त्वचा या संक्रमण के कारण हो सकते हैं।",
        },
        "possible_causes": [
            "Contact dermatitis (soaps, detergents, plants, metals)",
            "Fungal skin infection (ringworm) or viral rashes",
            "Urticaria (hives) from food, stress, or medicine sensitivity",
        ],
        "self_care": [
            "Avoid scratching; keep the area clean, dry, and cool.",
            "Use mild fragrance-free moisturizers or cool compresses.",
            "Stop any newly introduced cosmetic or detergent if irritation started right after.",
        ],
        "when_to_seek_care": [
            "Rapidly spreading rash with facial/lip swelling or trouble breathing (seek emergency care).",
            "Blisters, pus, fever, or painful rash affecting the eyes or mouth.",
        ],
        "recommended_service": "Dermatology / General Physician",
    },
    {
        "id": "fatigue_dizziness",
        "name": {"en": "Fatigue & Dizziness", "kn": "ಆಯಾಸ ಮತ್ತು ತಲೆತಿರುಗುವಿಕೆ", "hi": "थकान और चक्कर आना"},
        "keywords": ["fatigue", "tired", "weakness", "dizzy", "dizziness", "ಆಯಾಸ", "ತಲೆತಿರುಗುವಿಕೆ", "थकान", "कमजोरी", "चक्कर"],
        "overview": {
            "en": "Persistent tiredness or lightheadedness may relate to dehydration, inadequate sleep, iron/vitamin deficiencies (e.g., anemia, Vitamin B12/D), blood sugar dips, or inner-ear issues.",
            "kn": "ನಿರಂತರ ಆಯಾಸ ಅಥವಾ ತಲೆತಿರುಗುವಿಕೆ ನಿರ್ಜಲೀಕರಣ, ನಿದ್ರೆಯ ಕೊರತೆ, ರಕ್ತಹೀನತೆ ಅಥವಾ ವಿಟಮಿನ್ ಕೊರತೆಯಿಂದ ಉಂಟಾಗಬಹುದು.",
            "hi": "लगातार थकान या चक्कर आना पानी की कमी, नींद की कमी, एनीमिया, विटामिन की कमी या लो ब्लड शुगर से जुड़ा हो सकता है।",
        },
        "possible_causes": [
            "Dehydration, low blood pressure, or low blood sugar",
            "Anemia (low hemoglobin) or Vitamin B12 / Vitamin D deficiency",
            "Thyroid imbalance, viral recovery, or poor sleep quality",
        ],
        "self_care": [
            "Sit or lie down immediately if dizzy; hydrate with water or electrolytes.",
            "Stand up slowly from sitting or lying positions.",
            "Maintain balanced meals and regular sleep hygiene.",
        ],
        "when_to_seek_care": [
            "Fainting, chest palpitations, slurred speech, or sudden hearing loss.",
            "Persistent fatigue lasting several weeks despite good rest.",
        ],
        "recommended_service": "General Physician / Diagnostic Lab",
    },
]


# Medicine Reference Database imported from medicines_db.py (55+ tablets & medicines)


# ---------------------------------------------------------------------------
# 5. Lab / Medical Report Marker Reference & Parser
# ---------------------------------------------------------------------------

LAB_MARKERS: List[Dict[str, Any]] = [
    {
        "id": "hemoglobin",
        "name": "Hemoglobin (Hb)",
        "patterns": [r"\b(?:hemoglobin|haemoglobin|hb|hgb)\b\s*[:=\-]?\s*(\d+(?:\.\d+)?)"],
        "unit": "g/dL",
        "low": 12.0,
        "high": 17.5,
        "meaning": "Oxygen-carrying protein inside red blood cells.",
        "low_note": "Below typical adult range (~12.0–17.5 g/dL); commonly associated with anemia, iron/vitamin deficiency, or blood loss. Discuss with your doctor.",
        "high_note": "Above typical adult range; can occur with dehydration, smoking, or high-altitude living. Confirm with your doctor.",
        "normal_note": "Within typical general adult reference range (~12.0–17.5 g/dL; ranges vary slightly by sex and lab).",
    },
    {
        "id": "wbc",
        "name": "White Blood Cell Count (WBC / TLC)",
        "patterns": [r"\b(?:wbc|white\s*blood\s*cell[s]?|tlc|total\s*leukocyte\s*count)\b\s*[:=\-]?\s*(\d+(?:,\d+)*(?:\.\d+)?)"],
        "unit": "cells/µL (or x10^3/µL)",
        "low": 4000.0,
        "high": 11000.0,
        "scale_if_small": (1.0, 40.0, 1000.0),
        "meaning": "Immune cells that help the body fight infections and inflammation.",
        "low_note": "Below typical range (~4,000–11,000 /µL); may be seen in certain viral illnesses, medications, or bone marrow conditions.",
        "high_note": "Above typical range; often rises temporarily during infection, inflammation, or physical stress.",
        "normal_note": "Within typical adult reference range (~4,000–11,000 /µL).",
    },
    {
        "id": "platelets",
        "name": "Platelet Count (PLT)",
        "patterns": [r"\b(?:platelet[s]?(?:\s*count)?|plt)\b\s*[:=\-]?\s*(\d+(?:,\d+)*(?:\.\d+)?)"],
        "unit": "/µL (or Lakhs/µL)",
        "low": 150000.0,
        "high": 450000.0,
        "scale_if_small": (0.1, 15.0, 100000.0),
        "meaning": "Blood cell fragments essential for normal clotting and stopping bleeding.",
        "low_note": "Below typical range (~150,000–450,000 /µL); warrants prompt medical review (especially if fever or bruising is present).",
        "high_note": "Above typical range; can occur reactively with inflammation, iron deficiency, or other conditions.",
        "normal_note": "Within typical adult reference range (~150,000–450,000 /µL).",
    },
    {
        "id": "fasting_glucose",
        "name": "Fasting Blood Glucose (FBS)",
        "patterns": [r"\b(?:fasting\s*(?:blood\s*)?(?:glucose|sugar)|fbs|fpg)\b\s*[:=\-]?\s*(\d+(?:\.\d+)?)"],
        "unit": "mg/dL",
        "low": 70.0,
        "high": 99.0,
        "meaning": "Blood sugar level measured after at least 8 hours without food.",
        "low_note": "Below 70 mg/dL (possible low blood sugar / hypoglycemia).",
        "high_note": "Above 99 mg/dL (100–125 mg/dL is often classified as impaired fasting glucose; >=126 mg/dL requires physician evaluation for diabetes).",
        "normal_note": "Within typical normal fasting range (70–99 mg/dL).",
    },
    {
        "id": "hba1c",
        "name": "HbA1c (Glycated Hemoglobin)",
        "patterns": [r"\b(?:hba1c|a1c|glycated\s*hemoglobin)\b\s*[:=\-]?\s*(\d+(?:\.\d+)?)"],
        "unit": "%",
        "low": 4.0,
        "high": 5.6,
        "meaning": "Reflects average blood sugar levels over the past 2–3 months.",
        "low_note": "Below 4.0%; discuss with your physician in context of your full clinical history.",
        "high_note": "Above 5.6% (5.7–6.4% typically indicates prediabetes range; >=6.5% warrants physician evaluation for diabetes management).",
        "normal_note": "Within typical non-diabetic reference range (below 5.7%).",
    },
    {
        "id": "total_cholesterol",
        "name": "Total Cholesterol",
        "patterns": [r"\b(?:total\s*cholesterol|cholesterol[\s,]+total)\b\s*[:=\-]?\s*(\d+(?:\.\d+)?)"],
        "unit": "mg/dL",
        "low": 100.0,
        "high": 199.0,
        "meaning": "Combined measure of blood cholesterol (HDL, LDL, and part of triglycerides).",
        "low_note": "Lower than usual reference levels; review with your doctor alongside nutrition/health context.",
        "high_note": "Above desirable threshold (<200 mg/dL); cardiovascular risk depends on LDL, HDL, age, and blood pressure.",
        "normal_note": "Within desirable adult range (<200 mg/dL).",
    },
    {
        "id": "ldl",
        "name": "LDL Cholesterol",
        "patterns": [r"\b(?:ldl(?:\s*cholesterol)?)\b\s*[:=\-]?\s*(\d+(?:\.\d+)?)"],
        "unit": "mg/dL",
        "low": 0.0,
        "high": 99.0,
        "meaning": "Often called 'bad' cholesterol because excess levels can deposit in artery walls.",
        "low_note": "Low LDL.",
        "high_note": "Above optimal (<100 mg/dL); target levels vary depending on personal cardiovascular risk factors.",
        "normal_note": "Within optimal general adult target (<100 mg/dL).",
    },
    {
        "id": "hdl",
        "name": "HDL Cholesterol",
        "patterns": [r"\b(?:hdl(?:\s*cholesterol)?)\b\s*[:=\-]?\s*(\d+(?:\.\d+)?)"],
        "unit": "mg/dL",
        "low": 40.0,
        "high": 120.0,
        "meaning": "Often called 'good' cholesterol because it helps clear excess cholesterol from the blood.",
        "low_note": "Below 40 mg/dL; regular aerobic exercise and heart-healthy nutrition can help support HDL.",
        "high_note": "Elevated HDL; generally favorable, though very high values are interpreted in full clinical context.",
        "normal_note": "Within typical healthy range (>=40 mg/dL; >=60 mg/dL is considered protective).",
    },
    {
        "id": "triglycerides",
        "name": "Triglycerides",
        "patterns": [r"\b(?:triglycerides|tg)\b\s*[:=\-]?\s*(\d+(?:\.\d+)?)"],
        "unit": "mg/dL",
        "low": 0.0,
        "high": 149.0,
        "meaning": "A type of blood fat influenced by diet, sugars, alcohol, and metabolism.",
        "low_note": "Low triglycerides.",
        "high_note": "Above normal (<150 mg/dL); may reflect recent non-fasting meal, diet, or metabolic factors.",
        "normal_note": "Within normal fasting range (<150 mg/dL).",
    },
    {
        "id": "tsh",
        "name": "TSH (Thyroid Stimulating Hormone)",
        "patterns": [r"\b(?:tsh|thyroid\s*stimulating\s*hormone)\b\s*[:=\-]?\s*(\d+(?:\.\d+)?)"],
        "unit": "mIU/L",
        "low": 0.4,
        "high": 4.5,
        "meaning": "Pituitary hormone that regulates thyroid gland activity.",
        "low_note": "Below typical range (~0.4–4.5 mIU/L); can suggest overactive thyroid (hyperthyroidism) — interpret with Free T3/T4.",
        "high_note": "Above typical range (~0.4–4.5 mIU/L); can suggest underactive thyroid (hypothyroidism) — interpret with Free T4.",
        "normal_note": "Within typical adult reference range (~0.4–4.5 mIU/L).",
    },
    {
        "id": "creatinine",
        "name": "Serum Creatinine",
        "patterns": [r"\b(?:serum\s*creatinine|creatinine)\b\s*[:=\-]?\s*(\d+(?:\.\d+)?)"],
        "unit": "mg/dL",
        "low": 0.6,
        "high": 1.3,
        "meaning": "Waste product filtered by the kidneys; helps assess kidney function.",
        "low_note": "Slightly below typical range; can occur with lower muscle mass or pregnancy.",
        "high_note": "Above typical range (~0.6–1.3 mg/dL); may reflect dehydration, high muscle mass, medications, or kidney strain.",
        "normal_note": "Within typical adult reference range (~0.6–1.3 mg/dL).",
    },
    {
        "id": "vitamin_d",
        "name": "Vitamin D (25-OH)",
        "patterns": [r"\b(?:vitamin\s*d|25[\s-]*oh[\s-]*vitamin\s*d)\b\s*[:=\-]?\s*(\d+(?:\.\d+)?)"],
        "unit": "ng/mL",
        "low": 30.0,
        "high": 100.0,
        "meaning": "Essential vitamin supporting bone health, calcium absorption, and immune function.",
        "low_note": "Below sufficient level (~30 ng/mL; <20 ng/mL is commonly considered deficient). Discuss supplementation with a doctor.",
        "high_note": "Above 100 ng/mL; excess supplementation should be reviewed by a physician.",
        "normal_note": "Within typical sufficient range (30–100 ng/mL).",
    },
    {
        "id": "vitamin_b12",
        "name": "Vitamin B12",
        "patterns": [r"\b(?:vitamin\s*b12|vit\s*b12|cyanocobalamin)\b\s*[:=\-]?\s*(\d+(?:\.\d+)?)"],
        "unit": "pg/mL",
        "low": 200.0,
        "high": 900.0,
        "meaning": "Vitamin critical for nerve function, DNA synthesis, and red blood cell production.",
        "low_note": "Below ~200 pg/mL; deficiency can contribute to fatigue, tingling, or anemia.",
        "high_note": "Above ~900 pg/mL; often related to B12 supplements or multivitamins, though worth mentioning to your doctor.",
        "normal_note": "Within typical adult reference range (~200–900 pg/mL).",
    },
]


def parse_lab_report_text(text: str) -> List[Dict[str, Any]]:
    """Extract recognizable lab markers and provide non-diagnostic explanations."""
    if not text:
        return []

    findings: List[Dict[str, Any]] = []
    seen_ids = set()

    for marker in LAB_MARKERS:
        for pattern in marker["patterns"]:
            match = re.search(pattern, text, flags=re.IGNORECASE)
            if not match:
                continue
            raw_val = match.group(1).replace(",", "")
            try:
                val = float(raw_val)
            except ValueError:
                continue

            if "scale_if_small" in marker:
                s_min, s_max, factor = marker["scale_if_small"]
                if s_min <= val <= s_max:
                    val *= factor

            if val < marker["low"]:
                status = "Low"
                note = marker["low_note"]
            elif val > marker["high"]:
                status = "Elevated"
                note = marker["high_note"]
            else:
                status = "Typical Range"
                note = marker["normal_note"]

            if marker["id"] not in seen_ids:
                seen_ids.add(marker["id"])
                findings.append(
                    {
                        "id": marker["id"],
                        "name": marker["name"],
                        "value": round(val, 2) if val % 1 else int(val),
                        "unit": marker["unit"],
                        "status": status,
                        "reference_range": f"{marker['low']} – {marker['high']} {marker['unit']}",
                        "meaning": marker["meaning"],
                        "explanation": note,
                    }
                )
            break

    return findings


# ---------------------------------------------------------------------------
# 6. Healthcare Services & Helplines Directory
# ---------------------------------------------------------------------------

HEALTHCARE_SERVICES: List[Dict[str, Any]] = [
    {
        "id": "er",
        "type": "Hospital / Emergency",
        "name": "Hospital Emergency Room (ER) & Trauma Care",
        "when_to_visit": "Chest pain, breathing difficulty, stroke signs, severe bleeding, unconsciousness, major trauma, poisoning.",
        "availability": "24/7 Emergency",
        "helpline": "108 / 112 (India) | 911 (US)",
        "keywords": ["emergency", "chest", "breathing", "stroke", "bleeding", "accident", "trauma"],
    },
    {
        "id": "gp",
        "type": "Clinic",
        "name": "Primary Care / General Physician (GP) Clinic",
        "when_to_visit": "Fever, cough/cold, mild infections, headaches, stomach upset, routine health checkups, and lab report reviews.",
        "availability": "Daytime & Evening OPD",
        "helpline": "104 (State Health Helpline, India)",
        "keywords": ["fever", "cold", "cough", "headache", "checkup", "report", "general", "clinic"],
    },
    {
        "id": "pharmacy",
        "type": "Pharmacy",
        "name": "Licensed Community / 24x7 Pharmacy",
        "when_to_visit": "Filling doctor prescriptions, OTC symptom relief advice, ORS packets, checking medicine interactions.",
        "availability": "Daily / Selected 24/7",
        "helpline": "Ask a licensed pharmacist",
        "keywords": ["medicine", "pharmacy", "tablet", "chemist", "otc", "ors", "prescription"],
    },
    {
        "id": "diagnostics",
        "type": "Diagnostic Lab",
        "name": "Accredited Diagnostic & Pathology Laboratory",
        "when_to_visit": "Blood tests (CBC, HbA1c, Lipid Profile, Thyroid, LFT/KFT), urine tests, X-ray, ultrasound ordered by a doctor.",
        "availability": "Morning Fasting & Daytime Slots",
        "helpline": "NABL-accredited labs recommended",
        "keywords": ["blood test", "lab", "report", "cbc", "thyroid", "sugar", "cholesterol", "scan"],
    },
    {
        "id": "cardiology",
        "type": "Specialist Hospital",
        "name": "Cardiology Department (Heart Specialist)",
        "when_to_visit": "Ongoing high blood pressure, abnormal ECG/lipid follow-up, palpitations (use ER for sudden chest pain).",
        "availability": "OPD & Inpatient Care",
        "helpline": "Hospital Referral / Cardiology OPD",
        "keywords": ["heart", "bp", "blood pressure", "cholesterol", "palpitations", "cardiac"],
    },
    {
        "id": "dermatology",
        "type": "Specialist Clinic",
        "name": "Dermatology Clinic (Skin Specialist)",
        "when_to_visit": "Persistent rashes, eczema, fungal infections, acne, hair/nail disorders.",
        "availability": "Scheduled OPD",
        "helpline": "Specialist Appointment",
        "keywords": ["skin", "rash", "itching", "allergy", "acne", "fungal"],
    },
    {
        "id": "gastro",
        "type": "Specialist Clinic",
        "name": "Gastroenterology Clinic (Digestive Health)",
        "when_to_visit": "Chronic acidity/GERD, persistent abdominal pain, liver function abnormalities, chronic bowel changes.",
        "availability": "Scheduled OPD",
        "helpline": "Specialist Appointment",
        "keywords": ["stomach", "acidity", "liver", "digestive", "gastric", "ulcer"],
    },
    {
        "id": "tele_manas",
        "type": "Mental Health & Telehealth",
        "name": "Tele-MANAS / National Tele-Health Support",
        "when_to_visit": "Stress, anxiety, sleep difficulties, emotional distress, or confidential mental health counseling.",
        "availability": "24/7 Toll-Free Tele-Counseling",
        "helpline": "14416 / 1800-891-4416 (India)",
        "keywords": ["mental", "stress", "anxiety", "sleep", "depression", "counseling", "telehealth"],
    },
]


# ---------------------------------------------------------------------------
# 7. Intelligent Offline Fallback Response Generator
# ---------------------------------------------------------------------------

SYMPTOM_TO_TABLETS: Dict[str, List[str]] = {
    "fever": ["paracetamol", "ors"],
    "cough_cold": ["paracetamol", "cetirizine", "dextromethorphan", "ambroxol_guaifenesin"],
    "headache": ["paracetamol", "ibuprofen"],
    "stomach_pain": ["antacid_gel", "omeprazole", "pantoprazole", "famotidine"],
    "skin_rash": ["cetirizine", "clotrimazole_terbinafine"],
    "fatigue_dizziness": ["ors", "iron_folic_acid", "vitamin_d3", "methylcobalamin"],
}

DISEASE_TO_TABLETS: Dict[str, List[str]] = {
    "influenza": ["paracetamol", "ors"],
    "covid19": ["paracetamol", "ors"],
    "dengue": ["paracetamol", "ors"],
    "common_cold": ["paracetamol", "cetirizine", "fexofenadine"],
    "allergic_rhinitis": ["cetirizine", "levocetirizine", "fexofenadine", "loratadine"],
    "asthma": ["salbutamol", "budesonide", "montelukast"],
    "gerd_acidity": ["antacid_gel", "omeprazole", "pantoprazole", "famotidine"],
    "peptic_ulcer": ["omeprazole", "pantoprazole", "rabeprazole"],
    "gastroenteritis": ["ors", "ondansetron", "loperamide", "zinc_sulfate"],
    "constipation": ["ispaghula_lactulose"],
    "anemia": ["iron_folic_acid", "b_complex_vitc"],
    "vitamin_d_deficiency": ["vitamin_d3", "calcium_vitd"],
    "vitamin_b12_deficiency": ["methylcobalamin", "b_complex_vitc"],
    "hypothyroidism": ["levothyroxine"],
    "diabetes_type2": ["metformin", "glimepiride", "sitagliptin"],
    "prediabetes": ["metformin"],
    "hypertension": ["amlodipine", "telmisartan", "losartan"],
    "high_cholesterol": ["atorvastatin", "rosuvastatin"],
    "migraine": ["paracetamol", "ibuprofen", "sumatriptan"],
    "tension_headache": ["paracetamol", "ibuprofen"],
    "lower_back_pain": ["paracetamol", "ibuprofen", "diclofenac", "aceclofenac"],
    "osteoarthritis": ["paracetamol", "ibuprofen", "diclofenac", "aceclofenac"],
    "gout": ["naproxen", "allopurinol"],
    "fungal_infection": ["clotrimazole_terbinafine"],
    "urticaria": ["cetirizine", "levocetirizine", "fexofenadine"],
    "conjunctivitis": ["lubricating_eye_drops"],
    "uti": ["nitrofurantoin"],
    "typhoid": ["cefixime", "ors"],
    "acne": ["doxycycline"],
}

_MEDICINE_BY_ID: Dict[str, Dict[str, Any]] = {m["id"]: m for m in MEDICINE_DB}
_DISEASE_BY_ID: Dict[str, Dict[str, Any]] = {d["id"]: d for d in DISEASES_DB}
_SYMPTOM_BY_ID: Dict[str, Dict[str, Any]] = {s["id"]: s for s in SYMPTOM_KB}


def _build_voice_summary_for_symptom(loc: Dict[str, Any], tablets: List[Dict[str, Any]], lang: str) -> str:
    tablet_names = ", ".join(t["name"].split("(")[0].strip() for t in tablets[:2])
    care_tip = loc["self_care"][0] if loc.get("self_care") else ""
    seek_tip = loc["when_to_seek_care"][0] if loc.get("when_to_seek_care") else ""
    if lang == "kn":
        tab_part = f" ಸಾಮಾನ್ಯವಾಗಿ ಜನರು {tablet_names} ಮಾತ್ರೆ ಬಗ್ಗೆ ವೈದ್ಯರು ಅಥವಾ ಔಷಧಿಕಾರರನ್ನು ಕೇಳುತ್ತಾರೆ." if tablet_names else ""
        return f"{loc['name']} ಬಗ್ಗೆ ಮಾಹಿತಿ: {care_tip}{tab_part} {seek_tip} ಇದ್ದರೆ ವೈದ್ಯರನ್ನು ಭೇಟಿ ಮಾಡಿ."
    tab_part = f" Common options people ask a pharmacist about include {tablet_names}." if tablet_names else ""
    return f"For {loc['name']}, {care_tip}{tab_part} See a doctor if you notice {seek_tip}."


def _build_voice_summary_for_disease(loc: Dict[str, Any], tablets: List[Dict[str, Any]], lang: str) -> str:
    tablet_names = ", ".join(t["name"].split("(")[0].strip() for t in tablets[:2])
    sol = loc["care_solutions"][0] if loc.get("care_solutions") else ""
    if lang == "kn":
        tab_part = f" ವೈದ್ಯರ ಸಲಹೆಯಂತೆ {tablet_names} ಬಳಸಲಾಗುತ್ತದೆ." if tablet_names else ""
        return f"{loc['name']}: {loc['overview']} {sol}{tab_part}"
    tab_part = f" Common medication references include {tablet_names}." if tablet_names else ""
    return f"{loc['name']}. {loc['overview']} {sol}{tab_part}"


def _build_voice_summary_for_medicine(loc: Dict[str, Any], lang: str) -> str:
    precaution = loc["precautions"][0] if loc.get("precautions") else ""
    if lang == "kn":
        return f"{loc['name']}. {loc['uses']} ಮುಖ್ಯ ಎಚ್ಚರಿಕೆ: {precaution}"
    return f"{loc['name']}. {loc['uses']} Key precaution: {precaution}"


def _handle_followup_intent(
    intent: str, last_topic: Optional[Dict[str, Any]], lang: str
) -> Optional[Dict[str, Any]]:
    if not last_topic or not isinstance(last_topic, dict):
        return None
    t_type = last_topic.get("type")
    t_id = last_topic.get("id")
    if not t_type or not t_id:
        return None

    if t_type == "symptom" and t_id in _SYMPTOM_BY_ID:
        sym = _SYMPTOM_BY_ID[t_id]
        loc = localize_symptom(sym, lang)
        tablets = _resolve_tablets(SYMPTOM_TO_TABLETS.get(t_id, []), lang)
    elif t_type == "disease" and t_id in _DISEASE_BY_ID:
        dis = _DISEASE_BY_ID[t_id]
        loc = localize_disease(dis, lang)
        tablets = _resolve_tablets(DISEASE_TO_TABLETS.get(t_id, []), lang)
    elif t_type == "medicine" and t_id in _MEDICINE_BY_ID:
        med = _MEDICINE_BY_ID[t_id]
        loc_m = localize_medicine(med, lang)
        if intent == "followup:side_effects":
            eff = "\n".join(f"- {e}" for e in loc_m["side_effects"])
            hdr = f"**{loc_m['name']} — ಸಂಭವನೀಯ ಅಡ್ಡಪರಿಣಾಮಗಳು:**" if lang == "kn" else f"**{loc_m['name']} — Possible Side Effects:**"
            reply = f"{hdr}\n{eff}"
            return {
                "reply": reply,
                "voice_summary": f"{loc_m['name']}: " + ", ".join(loc_m["side_effects"][:3]),
                "category": "medicine",
                "source": "AB Healthcare",
                "suggested_tablets": [loc_m],
                "active_topic": last_topic,
            }
        if intent == "followup:precautions":
            pre = "\n".join(f"- {p}" for p in loc_m["precautions"])
            hdr = f"**{loc_m['name']} — ಮುನ್ನೆಚ್ಚರಿಕೆಗಳು:**" if lang == "kn" else f"**{loc_m['name']} — Safety Precautions:**"
            reply = f"{hdr}\n{pre}"
            return {
                "reply": reply,
                "voice_summary": loc_m["precautions"][0] if loc_m["precautions"] else reply,
                "category": "medicine",
                "source": "AB Healthcare",
                "suggested_tablets": [loc_m],
                "active_topic": last_topic,
            }
        return {
            "reply": _format_medicine_reply(med, lang),
            "voice_summary": _build_voice_summary_for_medicine(loc_m, lang),
            "category": "medicine",
            "source": "AB Healthcare",
            "suggested_tablets": [loc_m],
            "active_topic": last_topic,
        }
    else:
        return None

    # Follow-up on active Symptom or Disease
    if intent == "followup:tablet":
        if not tablets:
            msg = (
                f"{loc['name']} ಗೆ ನಿರ್ದಿಷ್ಟ OTC ಮಾತ್ರೆಗಿಂತ ವೈದ್ಯರ ಪರೀಕ್ಷೆ ಉತ್ತಮ."
                if lang == "kn"
                else f"For {loc['name']}, a doctor's evaluation is recommended rather than self-medicating with tablets."
            )
            return {
                "reply": msg,
                "voice_summary": msg,
                "category": t_type,
                "source": "AB Healthcare",
                "active_topic": last_topic,
            }
        block = _format_tablet_summary_block(tablets, lang)
        names = ", ".join(t["name"].split("(")[0].strip() for t in tablets[:2])
        vs = (
            f"{loc['name']} ಗೆ ಸಾಮಾನ್ಯವಾಗಿ {names} ಬಗ್ಗೆ ವೈದ್ಯರು ಅಥವಾ ಔಷಧಿಕಾರರು ಸಲಹೆ ನೀಡುತ್ತಾರೆ."
            if lang == "kn"
            else f"For {loc['name']}, common tablet references include {names}. Please confirm the right option and dose with a doctor or pharmacist."
        )
        return {
            "reply": block,
            "voice_summary": vs,
            "category": "medicine",
            "source": "AB Healthcare",
            "suggested_tablets": tablets,
            "active_topic": last_topic,
        }

    if intent == "followup:solutions":
        sol_list = loc.get("self_care") or loc.get("care_solutions") or []
        bullets = "\n".join(f"- {s}" for s in sol_list)
        hdr = f"**{loc['name']} — ಆರೈಕೆ ಪರಿಹಾರಗಳು:**" if lang == "kn" else f"**{loc['name']} — What You Can Do:**"
        return {
            "reply": f"{hdr}\n{bullets}",
            "voice_summary": " ".join(sol_list[:2]),
            "category": t_type,
            "source": "AB Healthcare",
            "suggested_tablets": tablets,
            "active_topic": last_topic,
        }

    if intent == "followup:doctor":
        seek_list = loc.get("when_to_seek_care") or []
        bullets = "\n".join(f"- {w}" for w in seek_list)
        hdr = (
            f"**{loc['name']} — ವೈದ್ಯರನ್ನು ಯಾವಾಗ ಭೇಟಿಯಾಗಬೇಕು ({loc['recommended_service']}):**"
            if lang == "kn"
            else f"**{loc['name']} — When to See a Doctor ({loc['recommended_service']}):**"
        )
        return {
            "reply": f"{hdr}\n{bullets}",
            "voice_summary": " ".join(seek_list[:2]),
            "category": t_type,
            "source": "AB Healthcare",
            "active_topic": last_topic,
        }

    if intent == "followup:side_effects" and tablets:
        first = tablets[0]
        eff = "\n".join(f"- {e}" for e in first["side_effects"])
        hdr = f"**{first['name']} — ಸಂಭವನೀಯ ಅಡ್ಡಪರಿಣಾಮಗಳು:**" if lang == "kn" else f"**{first['name']} — Possible Side Effects:**"
        return {
            "reply": f"{hdr}\n{eff}",
            "voice_summary": f"{first['name']}: " + ", ".join(first["side_effects"][:2]),
            "category": "medicine",
            "source": "AB Healthcare",
            "suggested_tablets": tablets,
            "active_topic": last_topic,
        }

    if intent == "followup:precautions" and tablets:
        first = tablets[0]
        pre = "\n".join(f"- {p}" for p in first["precautions"])
        hdr = f"**{first['name']} — ಮುನ್ನೆಚ್ಚರಿಕೆಗಳು:**" if lang == "kn" else f"**{first['name']} — Precautions:**"
        return {
            "reply": f"{hdr}\n{pre}",
            "voice_summary": first["precautions"][0] if first["precautions"] else "",
            "category": "medicine",
            "source": "AB Healthcare",
            "suggested_tablets": tablets,
            "active_topic": last_topic,
        }

    if intent == "followup:causes":
        causes = loc.get("possible_causes") or loc.get("common_symptoms") or []
        if causes:
            bullets = "\n".join(f"- {c}" for c in causes)
            hdr = f"**{loc['name']} — ಸಾಮಾನ್ಯ ಕಾರಣಗಳು/ಲಕ್ಷಣಗಳು:**" if lang == "kn" else f"**{loc['name']} — Common Causes & Signs:**"
            return {
                "reply": f"{hdr}\n{bullets}",
                "voice_summary": ", ".join(causes[:3]),
                "category": t_type,
                "source": "AB Healthcare",
                "active_topic": last_topic,
            }

    return None


def _dispatch_nlu_intent(
    intent: str, lang: str, last_topic: Optional[Dict[str, Any]]
) -> Optional[Dict[str, Any]]:
    if intent.startswith("smalltalk:"):
        key = intent.split(":", 1)[1]
        if key == "greeting":
            return _check_small_talk("hello", lang)
        if key == "how_are_you":
            return _check_small_talk("how are you", lang)
        if key == "thanks":
            return _check_small_talk("thanks", lang)
        if key == "nothing":
            return _check_small_talk("nothing", lang)
        if key in ("identity", "capabilities"):
            replies = {
                "en": "I'm AB Healthcare, your trained voice and chat health assistant. I can explain 52 health conditions, 58 tablets, symptoms, lab reports, and help you find care in English, Kannada, and Hindi.",
                "kn": "ನಾನು AB Healthcare, ನಿಮ್ಮ ಧ್ವನಿ ಮತ್ತು ಚಾಟ್ ಆರೋಗ್ಯ ಸಹಾಯಕ. 52 ಆರೋಗ್ಯ ಸಮಸ್ಯೆಗಳು, 58 ಮಾತ್ರೆಗಳು, ಲಕ್ಷಣಗಳು ಮತ್ತು ವರದಿಗಳ ಬಗ್ಗೆ ಕನ್ನಡ, ಇಂಗ್ಲಿಷ್ ಮತ್ತು ಹಿಂದಿಯಲ್ಲಿ ಮಾಹಿತಿ ನೀಡುತ್ತೇನೆ.",
                "hi": "मैं AB Healthcare हूँ, आपका स्वास्थ्य चैट और वॉइस सहायक। मैं 52 रोगों, 58 दवाइयों, लक्षणों और मेडिकल रिपोर्ट के बारे में हिन्दी, कन्नड़ और अंग्रेजी में जानकारी दे सकता हूँ।",
            }
            text = replies.get(lang, replies["en"])
            return {"reply": text, "voice_summary": text, "category": "general", "source": "AB Healthcare"}

    if intent.startswith("followup:"):
        return _handle_followup_intent(intent, last_topic, lang)

    if intent.startswith("symptom:"):
        sid = intent.split(":", 1)[1]
        sym = _SYMPTOM_BY_ID.get(sid)
        if sym:
            loc = localize_symptom(sym, lang)
            tablets = _resolve_tablets(SYMPTOM_TO_TABLETS.get(sid, []), lang)
            return {
                "reply": _format_symptom_reply(sym, lang, tablets),
                "voice_summary": _build_voice_summary_for_symptom(loc, tablets, lang),
                "category": "symptom",
                "source": "AB Healthcare (Trained Voice NLU)",
                "suggested_tablets": tablets,
                "active_topic": {"type": "symptom", "id": sid},
                "auto_navigate_tab": None,
            }

    if intent.startswith("disease:"):
        did = intent.split(":", 1)[1]
        dis = _DISEASE_BY_ID.get(did)
        if dis:
            loc = localize_disease(dis, lang)
            tablets = _resolve_tablets(DISEASE_TO_TABLETS.get(did, []), lang)
            return {
                "reply": _format_disease_reply(dis, lang, tablets),
                "voice_summary": _build_voice_summary_for_disease(loc, tablets, lang),
                "category": "disease",
                "source": "AB Healthcare (Trained Voice NLU)",
                "suggested_tablets": tablets,
                "active_topic": {"type": "disease", "id": did},
                "auto_navigate_tab": None,
            }

    if intent.startswith("medicine:"):
        mid = intent.split(":", 1)[1]
        med = _MEDICINE_BY_ID.get(mid)
        if med:
            loc_m = localize_medicine(med, lang)
            return {
                "reply": _format_medicine_reply(med, lang),
                "voice_summary": _build_voice_summary_for_medicine(loc_m, lang),
                "category": "medicine",
                "source": "AB Healthcare (Trained Voice NLU)",
                "suggested_tablets": [loc_m],
                "active_topic": {"type": "medicine", "id": mid},
                "auto_navigate_tab": None,
            }

    return None


def generate_offline_response(
    message: str, lang: str = "en", context: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """ChatGPT-style trained NLU + multi-turn context + exact clinical lookup."""
    lang = lang if lang in SUPPORTED_LANGUAGES else "en"
    q = _normalize_spoken_query(message)
    last_topic = (context or {}).get("last_topic") if isinstance(context, dict) else None

    small_talk = _check_small_talk(message, lang)
    if small_talk is not None:
        small_talk.setdefault("voice_summary", small_talk["reply"])
        return small_talk

    # 0. Trained Voice NLU check for Follow-ups & Persona when confident
    nlu_pred = _VOICE_NLU.predict(q)
    if nlu_pred is not None:
        pred_intent, pred_conf = nlu_pred
        if pred_intent.startswith(("smalltalk:", "followup:")) and pred_conf >= 0.36:
            res = _dispatch_nlu_intent(pred_intent, lang, last_topic)
            if res is not None:
                return res

    # 1. Exact/brand match for Medicines
    for med in MEDICINE_DB:
        loc_med = localize_medicine(med, lang)
        names_to_check = [
            med["id"].replace("_", " "),
            med["name"].lower(),
            loc_med["name"].lower(),
        ] + [b.lower().split("(")[0].strip() for b in med["common_brands"]]
        if any(tok and re.search(rf"\b{re.escape(tok)}\b", q) for tok in names_to_check):
            return {
                "reply": _format_medicine_reply(med, lang),
                "voice_summary": _build_voice_summary_for_medicine(loc_med, lang),
                "category": "medicine",
                "source": "AB Healthcare",
                "suggested_tablets": [loc_med],
                "active_topic": {"type": "medicine", "id": med["id"]},
                "auto_navigate_tab": None,
            }

    # 2. Direct everyday symptoms (e.g. "head pain", "fever", "cough")
    for symptom in SYMPTOM_KB:
        if any(kw in q for kw in symptom["keywords"]):
            loc_sym = localize_symptom(symptom, lang)
            tablets = _resolve_tablets(SYMPTOM_TO_TABLETS.get(symptom["id"], []), lang)
            return {
                "reply": _format_symptom_reply(symptom, lang, tablets),
                "voice_summary": _build_voice_summary_for_symptom(loc_sym, tablets, lang),
                "category": "symptom",
                "source": "AB Healthcare",
                "suggested_tablets": tablets,
                "active_topic": {"type": "symptom", "id": symptom["id"]},
                "auto_navigate_tab": None,
            }

    # 3. Direct Diseases & Care Solutions match
    for disease in DISEASES_DB:
        names = [
            disease["id"].replace("_", " "),
            disease["name"]["en"].lower(),
            disease["name"].get(lang, "").lower(),
        ]
        tokens = [t for t in (names + disease["keywords"]) if t]
        if any(tok in q for tok in tokens):
            loc_dis = localize_disease(disease, lang)
            tablets = _resolve_tablets(DISEASE_TO_TABLETS.get(disease["id"], []), lang)
            return {
                "reply": _format_disease_reply(disease, lang, tablets),
                "voice_summary": _build_voice_summary_for_disease(loc_dis, tablets, lang),
                "category": "disease",
                "source": "AB Healthcare",
                "suggested_tablets": tablets,
                "active_topic": {"type": "disease", "id": disease["id"]},
                "auto_navigate_tab": None,
            }

    # 4. Lab markers pasted directly in chat
    lab_findings = parse_lab_report_text(message)
    if lab_findings:
        header = "**ಪ್ರಯೋಗಾಲಯ ವರದಿ ವಿವರಣೆ (ಶೈಕ್ಷಣಿಕ):**\n" if lang == "kn" else "**Lab Report Marker Explanation:**\n"
        lines = [header]
        spoken_parts = []
        for f in lab_findings:
            lf = localize_lab_finding(f, lang)
            lines.append(
                f"- **{lf['name']}**: `{lf['value']} {lf['unit']}` (**{lf['status']}**, {lf['reference_range']}) — {lf['meaning']} {lf['explanation']}"
            )
            spoken_parts.append(f"{lf['name']} {lf['value']} {lf['unit']} ({lf['status']})")
        return {
            "reply": "\n".join(lines),
            "voice_summary": ", ".join(spoken_parts[:4]),
            "category": "report",
            "source": "AB Healthcare Lab Reference",
        }

    # 5. Trained Voice NLU Classifier (semantic TF-IDF + char n-gram cosine similarity)
    if nlu_pred is not None:
        pred_intent, pred_conf = nlu_pred
        if pred_conf >= 0.36:
            res = _dispatch_nlu_intent(pred_intent, lang, last_topic)
            if res is not None:
                return res

    # 6. High-precision token scoring against focused medical identifiers
    query_tokens = _tokenize_query(q)
    if query_tokens:
        best_score = 0
        best_result: Optional[Dict[str, Any]] = None

        for disease in DISEASES_DB:
            corpus = " ".join(
                [disease["name"]["en"], *disease["keywords"], *disease["common_symptoms"]]
            ).lower()
            score = sum(
                1 for tok in query_tokens if re.search(rf"\b{re.escape(tok)}\b", corpus)
            )
            if score > best_score:
                best_score = score
                loc_dis = localize_disease(disease, lang)
                tablets = _resolve_tablets(DISEASE_TO_TABLETS.get(disease["id"], []), lang)
                best_result = {
                    "reply": _format_disease_reply(disease, lang, tablets),
                    "voice_summary": _build_voice_summary_for_disease(loc_dis, tablets, lang),
                    "category": "disease",
                    "source": "AB Healthcare",
                    "suggested_tablets": tablets,
                    "active_topic": {"type": "disease", "id": disease["id"]},
                    "auto_navigate_tab": None,
                }

        for med in MEDICINE_DB:
            corpus = " ".join([med["name"], *med["common_brands"]]).lower()
            score = sum(
                1 for tok in query_tokens if re.search(rf"\b{re.escape(tok)}\b", corpus)
            )
            if score > best_score:
                best_score = score
                loc_med = localize_medicine(med, lang)
                best_result = {
                    "reply": _format_medicine_reply(med, lang),
                    "voice_summary": _build_voice_summary_for_medicine(loc_med, lang),
                    "category": "medicine",
                    "source": "AB Healthcare",
                    "suggested_tablets": [loc_med],
                    "active_topic": {"type": "medicine", "id": med["id"]},
                    "auto_navigate_tab": None,
                }

        if best_result is not None and best_score >= 1:
            return best_result

    # 7. Healthcare services fallback
    for svc in HEALTHCARE_SERVICES:
        if any(kw in q for kw in svc["keywords"]) or "hospital" in q or "clinic" in q or "doctor" in q or "ಆಸ್ಪತ್ರೆ" in q or "ವೈದ್ಯರು" in q:
            ls = localize_service(svc, lang)
            if lang == "kn":
                reply = (
                    f"**ಶಿಫಾರಸು ಮಾಡಿದ ಆರೋಗ್ಯ ಸೇವೆ: {ls['name']}** ({ls['type']})\n\n"
                    f"- **ಯಾವಾಗ ಭೇಟಿ ನೀಡಬೇಕು:** {ls['when_to_visit']}\n"
                    f"- **ಲಭ್ಯತೆ:** {ls['availability']}\n"
                    f"- **ಸಹಾಯವಾಣಿ:** {ls['helpline']}"
                )
            else:
                reply = (
                    f"**Recommended Service: {ls['name']}** ({ls['type']})\n\n"
                    f"- **When to Visit:** {ls['when_to_visit']}\n"
                    f"- **Availability:** {ls['availability']}\n"
                    f"- **Helpline:** {ls['helpline']}"
                )
            return {
                "reply": reply,
                "voice_summary": f"{ls['name']}. {ls['when_to_visit']}",
                "category": "service",
                "source": "AB Healthcare",
            }

    # 8. Concise ChatGPT-like clarifying response
    clarify = {
        "en": "I'd be glad to help! Could you share a bit more detail — such as your exact symptom (like fever, head pain, acidity, cough), a tablet name, or a lab test value?",
        "kn": "ಖಂಡಿತ ಸಹಾಯ ಮಾಡುತ್ತೇನೆ! ದಯವಿಟ್ಟು ನಿಮ್ಮ ನಿಖರವಾದ ಲಕ್ಷಣ (ಉದಾ: ಜ್ವರ, ತಲೆನೋವು, ಗ್ಯಾಸ್ಟ್ರಿಕ್), ಮಾತ್ರೆ ಹೆಸರು ಅಥವಾ ವರದಿ ವಿವರವನ್ನು ತಿಳಿಸಿ.",
        "hi": "मैं ज़रूर मदद करूँगा! कृपया थोड़ा स्पष्ट बताएं — जैसे आपका लक्षण (बुखार, सिर दर्द, एसिडिटी, खांसी), किसी दवाई/टैबलेट का नाम, या लैब टेस्ट का मान।",
    }
    text = clarify.get(lang, clarify["en"])
    return {
        "reply": text,
        "voice_summary": text,
        "category": "general",
        "source": "AB Healthcare",
    }


def localize_medicine(med: Dict[str, Any], lang: str = "en") -> Dict[str, Any]:
    if lang != "kn":
        return dict(med)
    kn = MEDICINES_KN.get(med["id"], {})
    return {
        "id": med["id"],
        "name": kn.get("name", med["name"]),
        "common_brands": med["common_brands"],
        "category": MED_CATEGORY_KN.get(med["category"], med["category"]),
        "category_key": med["category"].lower(),
        "dosage_form": FORM_KN.get(med.get("dosage_form", "Tablet"), med.get("dosage_form", "Tablet")),
        "rx_status": translate_rx_kn(med.get("rx_status", "")),
        "uses": kn.get("uses", med["uses"]),
        "precautions": kn.get("precautions", med["precautions"]),
        "side_effects": kn.get("side_effects", med["side_effects"]),
        "reference": med["reference"],
    }


def localize_disease(item: Dict[str, Any], lang: str = "en") -> Dict[str, Any]:
    local_name = item["name"].get(lang, item["name"]["en"])
    if lang != "kn":
        return {
            "id": item["id"],
            "category": item["category"],
            "category_key": item["category"].lower(),
            "name": local_name,
            "overview": item["overview"],
            "common_symptoms": item["common_symptoms"],
            "care_solutions": item["care_solutions"],
            "medical_management": item["medical_management"],
            "when_to_seek_care": item["when_to_seek_care"],
            "recommended_service": item["recommended_service"],
            "reference": item["reference"],
        }
    kn = DISEASES_KN.get(item["id"], {})
    return {
        "id": item["id"],
        "category": CATEGORY_KN.get(item["category"], item["category"]),
        "category_key": item["category"].lower(),
        "name": local_name,
        "overview": kn.get("overview", item["overview"]),
        "common_symptoms": kn.get("common_symptoms", item["common_symptoms"]),
        "care_solutions": kn.get("care_solutions", item["care_solutions"]),
        "medical_management": kn.get("medical_management", item["medical_management"]),
        "when_to_seek_care": kn.get("when_to_seek_care", item["when_to_seek_care"]),
        "recommended_service": kn.get("recommended_service", item["recommended_service"]),
        "reference": item["reference"],
    }


def localize_symptom(item: Dict[str, Any], lang: str = "en") -> Dict[str, Any]:
    base = {
        "id": item["id"],
        "name": item["name"].get(lang, item["name"]["en"]),
        "overview": item["overview"].get(lang, item["overview"]["en"]),
        "possible_causes": item["possible_causes"],
        "self_care": item["self_care"],
        "when_to_seek_care": item["when_to_seek_care"],
        "recommended_service": item["recommended_service"],
    }
    if lang == "kn" and item["id"] in SYMPTOMS_KN:
        kn = SYMPTOMS_KN[item["id"]]
        base.update(
            {
                "possible_causes": kn.get("possible_causes", base["possible_causes"]),
                "self_care": kn.get("self_care", base["self_care"]),
                "when_to_seek_care": kn.get("when_to_seek_care", base["when_to_seek_care"]),
                "recommended_service": kn.get("recommended_service", base["recommended_service"]),
            }
        )
    return base


def localize_service(svc: Dict[str, Any], lang: str = "en") -> Dict[str, Any]:
    if lang != "kn" or svc["id"] not in SERVICES_KN:
        return dict(svc)
    kn = SERVICES_KN[svc["id"]]
    return {
        "id": svc["id"],
        "type": kn["type"],
        "name": kn["name"],
        "when_to_visit": kn["when_to_visit"],
        "availability": kn["availability"],
        "helpline": kn["helpline"],
        "keywords": svc["keywords"],
    }


def localize_lab_finding(finding: Dict[str, Any], lang: str = "en") -> Dict[str, Any]:
    if lang != "kn" or finding["id"] not in LAB_MARKERS_KN:
        return dict(finding)
    kn = LAB_MARKERS_KN[finding["id"]]
    raw_status = finding["status"]
    return {
        **finding,
        "name": kn.get("name", finding["name"]),
        "status": LAB_STATUS_KN.get(raw_status, raw_status),
        "meaning": kn.get("meaning", finding["meaning"]),
        "explanation": kn.get(raw_status, finding["explanation"]),
    }


def _resolve_tablets(med_ids: List[str], lang: str = "en") -> List[Dict[str, Any]]:
    return [localize_medicine(_MEDICINE_BY_ID[mid], lang) for mid in med_ids if mid in _MEDICINE_BY_ID]


def _format_tablet_summary_block(tablets: List[Dict[str, Any]], lang: str = "en") -> str:
    if not tablets:
        return ""
    if lang == "kn":
        lines = ["**ಸಾಮಾನ್ಯವಾಗಿ ಬಳಸುವ ಮಾತ್ರೆ / ಔಷಧಿ ಮಾಹಿತಿ** *(ವೈದ್ಯರು ಅಥವಾ ಔಷಧಿಕಾರರನ್ನು ಕೇಳಿ — ವೈಯಕ್ತಿಕ ಪ್ರಮಾಣ ಶಿಫಾರಸು ಇಲ್ಲ)*:"]
        for t in tablets:
            brands = ", ".join(t["common_brands"][:3])
            lines.append(
                f"- **{t['name']}** ({t.get('dosage_form', 'ಮಾತ್ರೆ')} • *{t.get('rx_status', '')}* | ಬ್ರಾಂಡ್‌ಗಳು: {brands}) — {t['uses']}"
            )
        return "\n".join(lines)
    if lang == "hi":
        lines = ["**सामान्य रूप से उपयोग की जाने वाली टैबलेट / दवाइयाँ** *(डॉक्टर या फार्मासिस्ट से पूछें — व्यक्तिगत खुराक सलाह नहीं)*:"]
    else:
        lines = ["**Commonly Used Tablet / Medicine References** *(consult a doctor or pharmacist — no personalized dosage)*:"]
    for t in tablets:
        brands = ", ".join(t["common_brands"][:3])
        lines.append(
            f"- **{t['name']}** ({t.get('dosage_form', 'Tablet')} • *{t.get('rx_status', 'Consult Doctor')}* | Brands: {brands}) — {t['uses']}"
        )
    return "\n".join(lines)


def _format_symptom_reply(symptom: Dict[str, Any], lang: str, tablets: List[Dict[str, Any]]) -> str:
    loc = localize_symptom(symptom, lang)
    care = "\n".join(f"- {s}" for s in loc["self_care"])
    seek = "\n".join(f"- {w}" for w in loc["when_to_seek_care"])
    tablet_block = _format_tablet_summary_block(tablets, lang)
    tablet_section = f"\n\n{tablet_block}" if tablet_block else ""

    if lang == "kn":
        return (
            f"**{loc['name']}**\n\n"
            f"{loc['overview']}\n\n"
            f"**ನೀವು ಮಾಡಬಹುದಾದ ಸುರಕ್ಷಿತ ಆರೈಕೆ ಮತ್ತು ಪರಿಹಾರಗಳು:**\n{care}"
            f"{tablet_section}\n\n"
            f"**ವೈದ್ಯರನ್ನು ಯಾವಾಗ ಭೇಟಿಯಾಗಬೇಕು ({loc['recommended_service']}):**\n{seek}"
        )
    return (
        f"**{loc['name']}**\n\n"
        f"{loc['overview']}\n\n"
        f"**What You Can Do (Solutions):**\n{care}"
        f"{tablet_section}\n\n"
        f"**When to See a Doctor ({loc['recommended_service']}):**\n{seek}"
    )


def _format_medicine_reply(med: Dict[str, Any], lang: str) -> str:
    loc = localize_medicine(med, lang)
    precautions = "\n".join(f"- {p}" for p in loc["precautions"])
    effects = "\n".join(f"- {e}" for e in loc["side_effects"])
    brands = ", ".join(loc["common_brands"])
    if lang == "kn":
        return (
            f"**{loc['name']}** — *{loc['category']}*\n"
            f"ರೂಪ: {loc['dosage_form']} • ಲಭ್ಯತೆ: {loc['rx_status']} • ಬ್ರಾಂಡ್‌ಗಳು: {brands}\n\n"
            f"**ಉಪಯೋಗಗಳು:** {loc['uses']}\n\n"
            f"**ಮುಖ್ಯ ಮುನ್ನೆಚ್ಚರಿಕೆಗಳು (ಪ್ರಮಾಣ ಸಲಹೆ ಇಲ್ಲ):**\n{precautions}\n\n"
            f"**ಸಂಭವನೀಯ ಅಡ್ಡಪರಿಣಾಮಗಳು:**\n{effects}"
        )
    return (
        f"**{loc['name']}** — *{loc['category']}*\n"
        f"Form: {loc.get('dosage_form', 'Tablet')} • Access: {loc.get('rx_status', 'Consult Doctor/Pharmacist')} • Brands: {brands}\n\n"
        f"**What It Is Used For:** {loc['uses']}\n\n"
        f"**Key Precautions (No Personalized Dosage):**\n{precautions}\n\n"
        f"**Possible Side Effects:**\n{effects}"
    )


def _format_disease_reply(disease: Dict[str, Any], lang: str, tablets: List[Dict[str, Any]]) -> str:
    loc = localize_disease(disease, lang)
    symptoms = ", ".join(loc["common_symptoms"])
    solutions = "\n".join(f"- {c}" for c in loc["care_solutions"])
    seek = "\n".join(f"- {w}" for w in loc["when_to_seek_care"])
    tablet_block = _format_tablet_summary_block(tablets, lang)
    tablet_section = f"\n\n{tablet_block}" if tablet_block else ""
    if lang == "kn":
        return (
            f"**{loc['name']}** — *{loc['category']}*\n\n"
            f"{loc['overview']}\n"
            f"**ಸಾಮಾನ್ಯ ಲಕ್ಷಣಗಳು:** {symptoms}\n\n"
            f"**ಸುರಕ್ಷಿತ ಆರೈಕೆ ಮತ್ತು ಜೀವನಶೈಲಿ ಪರಿಹಾರಗಳು:**\n{solutions}"
            f"{tablet_section}\n\n"
            f"**ವೈದ್ಯಕೀಯ ಚಿಕಿತ್ಸಾ ಮಾಹಿತಿ:** {loc['medical_management']}\n\n"
            f"**ವೈದ್ಯರನ್ನು ಯಾವಾಗ ಭೇಟಿಯಾಗಬೇಕು ({loc['recommended_service']}):**\n{seek}"
        )
    return (
        f"**{loc['name']}** — *{loc['category']}*\n\n"
        f"{loc['overview']}\n"
        f"**Common Symptoms:** {symptoms}\n\n"
        f"**Care & Lifestyle Solutions:**\n{solutions}"
        f"{tablet_section}\n\n"
        f"**Medical Treatment Overview:** {loc['medical_management']}\n\n"
        f"**When to Seek Care ({loc['recommended_service']}):**\n{seek}"
    )


VOICE_KEYWORD_ALIASES: Dict[str, str] = {
    # Spoken pain / symptom phrases (English, Hindi, Kannada)
    "सिर दर्द": "head pain",
    "सर दर्द": "head pain",
    "सिरदर्द": "head pain",
    "बुखार": "fever",
    "खांसी": "cough",
    "जुकाम": "cold",
    "पेट दर्द": "stomach pain",
    "कमर दर्द": "lower back pain",
    "जोड़ों का दर्द": "osteoarthritis",
    "ದಿನದ ತಲೆನೋವು": "head pain",
    "ತಲೆನೋವು": "head pain",
    "ತಲೆ ನೋವು": "head pain",
    "ಜ್ವರ": "fever",
    "ಕೆಮ್ಮು": "cough",
    "ಶೀತ": "cold",
    "ಹೊಟ್ಟೆ ನೋವು": "stomach pain",
    "ಬೆನ್ನು ನೋವು": "lower back pain",
    "ಮಂಡಿ ನೋವು": "osteoarthritis",
    # Hindi spoken medicines & diseases -> canonical English lookup tokens
    "पारासिटामोल": "paracetamol",
    "पेरासिटामोल": "paracetamol",
    "डोलो": "dolo",
    "क्रोसिन": "crocin",
    "इबुप्रोफेन": "ibuprofen",
    "सिट्रिज़िन": "cetirizine",
    "सेटिरिज़िन": "cetirizine",
    "ओमेप्राजोल": "omeprazole",
    "पैंटोप्राजोल": "pantoprazole",
    "मेटफॉर्मिन": "metformin",
    "अमोक्सिसिलिन": "amoxicillin",
    "एज़िथ्रोमाइसिन": "azithromycin",
    "अटोरवास्टेटिन": "atorvastatin",
    "ओआरएस": "ors",
    "शुगर": "diabetes",
    "मधुमेह": "diabetes",
    "डायबिटीज": "diabetes",
    "बीपी": "hypertension",
    "रक्तचाप": "hypertension",
    "डेंगू": "dengue",
    "मलेरिया": "malaria",
    "टाइफाइड": "typhoid",
    "अस्थमा": "asthma",
    "दमा": "asthma",
    "माइग्रेन": "migraine",
    "एसिडिटी": "acidity",
    "गैस": "acidity",
    "एनीमिया": "anemia",
    "थायरॉइड": "hypothyroidism",
    # Kannada spoken medicines & diseases -> canonical English lookup tokens
    "ಪ್ಯಾರಾಸಿಟಮಾಲ್": "paracetamol",
    "ಡೋಲೋ": "dolo",
    "ಕ್ರೋಸಿನ್": "crocin",
    "ಇಬುಪ್ರೊಫೆನ್": "ibuprofen",
    "ಸಿಟ್ರಿಜಿನ್": "cetirizine",
    "ಒಮೆಪ್ರಜೋಲ್": "omeprazole",
    "ಪ್ಯಾಂಟೋಪ್ರಜೋಲ್": "pantoprazole",
    "ಮೆಟ್‌ಫಾರ್ಮಿನ್": "metformin",
    "ಮೆಟ್ಫಾರ್ಮಿನ್": "metformin",
    "ಅಮಾಕ್ಸಿಸಿಲಿನ್": "amoxicillin",
    "ಅಜಿಥ್ರೋಮೈಸಿನ್": "azithromycin",
    "ಓಆರ್‌ಎಸ್": "ors",
    "ಮಧುಮೇಹ": "diabetes",
    "ಸಕ್ಕರೆ ಕಾಯಿಲೆ": "diabetes",
    "ಬಿಪಿ": "hypertension",
    "ರಕ್ತದೊತ್ತಡ": "hypertension",
    "ಡೆಂಗ್ಯೂ": "dengue",
    "ಮಲೇರಿಯಾ": "malaria",
    "ಟೈಫಾಯಿಡ್": "typhoid",
    "ಆಸ್ತಮಾ": "asthma",
    "ಮೈಗ್ರೇನ್": "migraine",
    "ಗ್ಯಾಸ್ಟ್ರಿಕ್": "acidity",
    "ರಕ್ತಹೀನತೆ": "anemia",
    "ಥೈರಾಯ್ಡ್": "hypothyroidism",
}


def _normalize_spoken_query(text: str) -> str:
    q = (text or "").lower()
    for spoken, canonical in VOICE_KEYWORD_ALIASES.items():
        if spoken in q:
            q = f"{q} {canonical}"
    return q


_STOP_WORDS = {
    "i", "me", "my", "am", "is", "are", "was", "were", "have", "has", "had", "do", "does",
    "did", "didn't", "didnt", "can", "could", "should", "would", "will", "what", "which",
    "who", "how", "why", "when", "where", "tell", "about", "the", "a", "an", "and", "or",
    "for", "to", "of", "in", "on", "with", "from", "this", "that", "it", "please", "help",
    "give", "take", "taking", "need", "want", "feel", "feeling", "get", "getting",
    "tablet", "tablets", "medicine", "medicines", "pill", "pills", "solution", "cure",
    "today", "day", "time", "good", "bad", "well", "fine", "great", "something", "anything",
    "nothing", "name", "question", "health", "assistant", "ab", "healthcare", "mediguide",
    "you", "your", "doing", "morning", "evening", "afternoon", "night", "really", "very",
    "much", "little", "some", "any", "more", "also", "just", "now", "here", "there",
    "say", "said", "speak", "speaking", "talk", "talking", "told", "hear", "heard",
    "didn", "not", "no", "yes", "symptom", "symptoms", "condition", "conditions",
}

_SYNONYMS: Dict[str, str] = {
    "hurting": "pain",
    "hurts": "pain",
    "hurt": "pain",
    "aching": "pain",
    "ache": "pain",
    "paining": "pain",
    "head": "headache",
    "belly": "stomach",
    "tummy": "stomach",
    "gastric": "acidity",
    "burning": "acidity",
    "puking": "vomiting",
    "loose": "diarrhea",
    "motion": "diarrhea",
    "tiredness": "fatigue",
    "sleepy": "fatigue",
    "sleepless": "insomnia",
    "sugar": "diabetes",
    "bp": "hypertension",
    "itchy": "itching",
    "pimples": "acne",
    "joint": "osteoarthritis",
    "knee": "osteoarthritis",
    "back": "lower back pain",
    "throat": "cough_cold",
    "tooth": "paracetamol",
    "period": "mefenamic_acid",
    "cramps": "mefenamic_acid",
}


def _tokenize_query(q: str) -> List[str]:
    words = re.findall(r"[\w\u0900-\u097F\u0C80-\u0CFF]+", q.lower())
    tokens: List[str] = []
    for w in words:
        if w in _STOP_WORDS or len(w) <= 1:
            continue
        tokens.append(w)
        if w in _SYNONYMS:
            tokens.extend(_SYNONYMS[w].split())
    return list(dict.fromkeys(tokens))


def _check_small_talk(q: str, lang: str) -> Optional[Dict[str, Any]]:
    clean = re.sub(r"[^\w\s\u0900-\u097F\u0C80-\u0CFF]", "", q.strip().lower()).strip()
    greetings = {"hi", "hello", "hey", "hii", "hlo", "good morning", "good evening", "good afternoon", "namaste", "namaskara", "नमस्ते", "ನಮಸ್ಕಾರ", "ಹಾಯ್", "ಹಲೋ"}
    thanks = {"thanks", "thank you", "thx", "ok", "okay", "fine", "great", "alright", "धन्यवाद", "शुक्रिया", "ಧನ್ಯವಾದ"}
    nothing_phrases = {"nothing", "no", "no thanks", "never mind", "nevermind", "i didnt say anything", "i did not say anything", "nothing much"}
    status_phrases = {"how are you", "how r u", "who are you", "what can you do", "what is your name", "help me"}

    if clean in greetings:
        replies = {
            "en": "Hi! I'm AB Healthcare Assistant. How can I help you today?",
            "kn": "ನಮಸ್ಕಾರ! ನಾನು AB Healthcare ಸಹಾಯಕ. ಇಂದು ನಿಮಗೆ ಹೇಗೆ ಸಹಾಯ ಮಾಡಲಿ?",
            "hi": "नमस्ते! मैं AB Healthcare सहायक हूँ। आज मैं आपकी क्या मदद कर सकता हूँ?",
        }
        return {"reply": replies.get(lang, replies["en"]), "category": "general", "source": "AB Healthcare"}

    if clean in status_phrases:
        replies = {
            "en": "I'm doing well and ready to help! Tell me a symptom (like head pain or fever), ask about a tablet, or ask about any health condition.",
            "kn": "ನಾನು ಚೆನ್ನಾಗಿದ್ದೇನೆ ಮತ್ತು ಸಹಾಯ ಮಾಡಲು ಸಿದ್ಧನಿದ್ದೇನೆ! ನಿಮ್ಮ ರೋಗಲಕ್ಷಣ, ಮಾತ್ರೆ ಅಥವಾ ಆರೋಗ್ಯ ಪ್ರಶ್ನೆಯನ್ನು ಕೇಳಿ.",
            "hi": "मैं बिल्कुल ठीक हूँ और मदद के लिए तैयार हूँ! अपने लक्षण, किसी टैबलेट या स्वास्थ्य समस्या के बारे में पूछें।",
        }
        return {"reply": replies.get(lang, replies["en"]), "category": "general", "source": "AB Healthcare"}

    if clean in nothing_phrases:
        replies = {
            "en": "Okay, no problem! Just speak or type whenever you have a health question.",
            "kn": "ಸರಿ, ತೊಂದರೆ ಇಲ್ಲ! ನಿಮಗೆ ಆರೋಗ್ಯ ಪ್ರಶ್ನೆ ಇದ್ದಾಗ ಕೇಳಿ.",
            "hi": "ठीक है, कोई बात नहीं! जब भी कोई स्वास्थ्य प्रश्न हो तो बोलें या लिखें।",
        }
        return {"reply": replies.get(lang, replies["en"]), "category": "general", "source": "AB Healthcare"}

    if clean in thanks:
        replies = {
            "en": "You're welcome! Ask me anytime if you have another symptom, tablet, or report question.",
            "kn": "ಧನ್ಯವಾದಗಳು! ನಿಮಗೆ ಬೇರೆ ಯಾವುದೇ ಆರೋಗ್ಯ ಅಥವಾ ಔಷಧಿ ಪ್ರಶ್ನೆ ಇದ್ದರೆ ಕೇಳಿ.",
            "hi": "आपका स्वागत है! कोई अन्य लक्षण, दवाई या रिपोर्ट से जुड़ा प्रश्न हो तो कभी भी पूछें।",
        }
        return {"reply": replies.get(lang, replies["en"]), "category": "general", "source": "AB Healthcare"}
    return None
