"""
Train AB Healthcare Conversational Voice Assistant NLU Model (TF-IDF Word + Char N-Gram Classifier).
Trains on natural-language conversational queries across:
- 6 Everyday Symptoms
- 52 Health Conditions & Solutions
- 58 Tablets & Medicines
- 6 Multi-turn Follow-up Intents (tablet, side_effects, precautions, solutions, doctor, causes)
- Small-talk & Service Intents (English, Kannada, Hindi, Romanized)

Saves trained model artifact to: models/voice_nlu_model.json
"""

from __future__ import annotations

import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Dict, List, Tuple

from diseases_db import DISEASES_DB
from medicines_db import MEDICINE_DB
from voice_nlu import VoiceNLUModel, extract_features

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "voice_nlu_model.json"


def build_training_corpus() -> List[Tuple[str, str]]:
    """Build labeled training utterances for every intent, symptom, disease, and tablet."""
    samples: List[Tuple[str, str]] = []

    def add(intent: str, phrases: List[str]) -> None:
        for p in phrases:
            if p.strip():
                samples.append((intent, p.strip()))

    # 1. Conversational Small-Talk & Assistant Persona
    add("smalltalk:greeting", [
        "hi", "hello", "hey", "hello there", "hi ab healthcare", "good morning",
        "good afternoon", "good evening", "namaste", "namaskara", "ನಮಸ್ಕಾರ", "ಹಲೋ", "नमस्ते",
    ])
    add("smalltalk:how_are_you", [
        "how are you", "how are you doing", "how r u", "are you fine",
        "ಹೇಗಿದ್ದೀರಾ", "आप कैसे हैं", "कैसे हो",
    ])
    add("smalltalk:identity", [
        "who are you", "what is your name", "what are you", "introduce yourself",
        "ನೀವು ಯಾರು", "ನಿಮ್ಮ ಹೆಸರೇನು", "आप कौन हैं", "तुम्हारा नाम क्या है",
    ])
    add("smalltalk:capabilities", [
        "what can you do", "how can you help me", "what do you know", "help me",
        "ನೀವು ಏನು ಮಾಡಬಹುದು", "आप क्या कर सकते हैं",
    ])
    add("smalltalk:thanks", [
        "thank you", "thanks", "thanks a lot", "ok thanks", "okay fine", "great",
        "ಧನ್ಯವಾದಗಳು", "ಥ್ಯಾಂಕ್ಸ್", "धन्यवाद", "शुक्रिया",
    ])
    add("smalltalk:nothing", [
        "nothing", "no thanks", "never mind", "i didn't say anything", "not now",
        "ಏನೂ ಇಲ್ಲ", "कुछ नहीं",
    ])

    # 2. Multi-Turn Follow-up Intents (ChatGPT-style context continuation)
    add("followup:tablet", [
        "which tablet should i take", "what tablet for this", "any tablet for this",
        "which medicine helps", "medicine name", "tablet name", "what pill",
        "suggest a tablet", "take me to the tablet", "which tablet",
        "ಯಾವ ಮಾತ್ರೆ ತೆಗೆದುಕೊಳ್ಳಬೇಕು", "ಮಾತ್ರೆ ಹೆಸರು ಹೇಳಿ", "ಯಾವ ಔಷಧಿ",
        "कौन सी गोली लूं", "कौन सी दवा लूं", "टैबलेट बताओ",
    ])
    add("followup:side_effects", [
        "any side effects", "what are the side effects", "is it harmful",
        "side effects of this", "does it cause problem", "any reactions",
        "ಅಡ್ಡಪರಿಣಾಮಗಳಿವೆಯೇ", "ಸೈಡ್ ಎಫೆಕ್ಟ್ಸ್ ಏನು", "इसके साइड इफेक्ट क्या हैं",
    ])
    add("followup:precautions", [
        "precautions", "what precautions should i take", "what to avoid",
        "can i take it empty stomach", "is it safe in pregnancy", "safety tips",
        "ಮುನ್ನೆಚ್ಚರಿಕೆಗಳು ಏನು", "ಏನು ಮಾಡಬಾರದು", "सावधानियाँ क्या हैं",
    ])
    add("followup:solutions", [
        "what is the solution", "home remedy", "what should i do", "how to cure this",
        "natural remedy", "what food should i eat", "diet for this", "how to reduce it",
        "ಪರಿಹಾರ ಏನು", "ಮನೆಮದ್ದು ಏನು", "ಏನು ತಿನ್ನಬೇಕು", "इसका उपाय क्या है", "घरेलू उपाय",
    ])
    add("followup:doctor", [
        "when should i see a doctor", "is this serious", "should i go to hospital",
        "when is it emergency", "which doctor to visit", "do i need a doctor",
        "ವೈದ್ಯರನ್ನು ಯಾವಾಗ ನೋಡಬೇಕು", "ಆಸ್ಪತ್ರೆಗೆ ಹೋಗಬೇಕಾ", "डॉक्टर को कब दिखाएं",
    ])
    add("followup:causes", [
        "why does this happen", "what causes this", "reason for this",
        "how did i get this", "why am i having this",
        "ಇದು ಯಾಕೆ ಬರುತ್ತದೆ", "ಕಾರಣ ಏನು", "यह क्यों होता है",
    ])

    # 3. Everyday Symptoms
    symptom_phrases = {
        "symptom:fever": [
            "i have fever", "high temperature", "body is hot", "chills and fever",
            "feeling feverish", "mild fever since yesterday", "jwara", "ಜ್ವರ ಬಂದಿದೆ", "ನನಗೆ ಜ್ವರ", "मुझे बुखार है",
        ],
        "symptom:cough_cold": [
            "cough and cold", "i have cough", "running nose", "blocked nose", "sneezing a lot",
            "sore throat", "throat pain", "throat hurts", "wet cough", "dry cough",
            "ಕೆಮ್ಮು ಮತ್ತು ಶೀತ", "ಗಂಟಲು ನೋವು", "खांसी और जुकाम", "गले में दर्द",
        ],
        "symptom:headache": [
            "head pain", "headache", "my head hurts", "my head is hurting badly", "head ache",
            "pain in my head", "forehead pain", "sir dard", "tale novu",
            "ತಲೆ ನೋವು", "ತಲೆನೋವು", "ನನಗೆ ತಲೆ ನೋವು", "सिर दर्द", "सर दर्द", "सिर में दर्द",
        ],
        "symptom:stomach_pain": [
            "stomach pain", "stomach ache", "belly pain", "tummy hurting", "abdominal cramps",
            "nausea and vomiting", "loose motion", "stomach upset", "indigestion",
            "ಹೊಟ್ಟೆ ನೋವು", "ವಾಂತಿ ಭೇದಿ", "पेट दर्द", "पेट खराब",
        ],
        "symptom:skin_rash": [
            "skin rash", "body itching", "red spots on skin", "skin allergy", "itching all over",
            "ಚರ್ಮದ ದದ್ದು", "ತುರಿಕೆ", "त्वचा पर दाने", "खुजली हो रही है",
        ],
        "symptom:fatigue_dizziness": [
            "feeling tired", "fatigue and weakness", "feeling dizzy", "head spinning",
            "low energy", "weakness in body", "ayasa", "ಆಯಾಸ ಮತ್ತು ತಲೆತಿರುಗುವಿಕೆ", "थकान और कमजोरी", "चक्कर आ रहे हैं",
        ],
    }
    for intent, plist in symptom_phrases.items():
        add(intent, plist)

    # 4. All 52 Diseases & Health Conditions
    for dis in DISEASES_DB:
        intent = f"disease:{dis['id']}"
        name_en = dis["name"]["en"]
        name_kn = dis["name"].get("kn", "")
        name_hi = dis["name"].get("hi", "")
        phrases = [
            name_en,
            f"tell me about {name_en}",
            f"what is {name_en}",
            f"solution for {name_en}",
            f"how to manage {name_en}",
            f"how to control {name_en}",
            f"treatment for {name_en}",
            f"remedy for {name_en}",
            f"symptoms of {name_en}",
            *dis["keywords"],
            *dis["common_symptoms"],
        ]
        if dis["id"] == "diabetes_type2":
            phrases.extend(["high blood sugar", "control high blood sugar", "sugar level high", "ಸಕ್ಕರೆ ಕಾಯಿಲೆ ನಿಯಂತ್ರಣ", "शुगर कम कैसे करें"])
        if dis["id"] == "hypertension":
            phrases.extend(["high blood pressure", "control high bp", "bp is high", "ಬಿಪಿ ಜಾಸ್ತಿ ಆಗಿದೆ"])
        if dis["id"] == "uti":
            phrases.extend(["burning sensation when passing urine", "pain while passing urine", "urine burning"])
        if dis["id"] == "insomnia":
            phrases.extend(["i cannot sleep at night", "cant sleep at night", "trouble sleeping"])
        if name_kn:
            phrases.extend([name_kn, f"{name_kn} ಬಗ್ಗೆ ಹೇಳಿ", f"{name_kn} ಪರಿಹಾರ"])
        if name_hi:
            phrases.extend([name_hi, f"{name_hi} के बारे में बताओ", f"{name_hi} का उपाय"])
        add(intent, phrases)

    # 5. All 58 Tablets & Medicines
    for med in MEDICINE_DB:
        intent = f"medicine:{med['id']}"
        clean_name = med["name"].split("(")[0].strip()
        phrases = [
            med["name"],
            clean_name,
            f"tell me about {clean_name}",
            f"what is {clean_name} used for",
            f"{clean_name} tablet uses",
            f"{clean_name} precautions and side effects",
            f"{clean_name} side effects",
            f"can i take {clean_name}",
        ]
        for brand in med["common_brands"]:
            b = brand.split("(")[0].strip()
            phrases.extend([b, f"{b} tablet", f"tell me about {b}", f"{b} uses"])
        add(intent, phrases)

    # 6. Healthcare Service Finder
    add("service:finder", [
        "find hospital", "where is clinic", "nearest pharmacy", "diagnostic lab",
        "which doctor should i visit", "need blood test", "hospital helpline",
        "ಆಸ್ಪತ್ರೆ ಹುಡುಕಿ", "अस्पताल खोजें",
    ])

    return samples


def train_and_save() -> Dict[str, float]:
    corpus = build_training_corpus()
    n_docs = len(corpus)

    # Document frequency for IDF
    df: Counter = Counter()
    doc_feats: List[Tuple[str, Counter]] = []
    for intent, text in corpus:
        feats = extract_features(text)
        counts = Counter(feats)
        doc_feats.append((intent, counts))
        for f in counts:
            df[f] += 1

    # Keep informative vocabulary (prune singleton char-grams across huge corpus if needed, keep all word/bigrams)
    vocab: Dict[str, int] = {}
    idf: List[float] = []
    for feat, freq in df.items():
        if feat.startswith("c:") and freq < 2:
            continue
        idx = len(vocab)
        vocab[feat] = idx
        idf.append(math.log((1.0 + n_docs) / (1.0 + freq)) + 1.0)

    # Compute normalized TF-IDF centroid + compact exemplar vectors
    intent_sums: Dict[str, Dict[int, float]] = defaultdict(lambda: defaultdict(float))
    exemplars: List[List[object]] = []

    for intent, counts in doc_feats:
        vec: Dict[int, float] = {}
        norm_sq = 0.0
        for feat, tf in counts.items():
            idx = vocab.get(feat)
            if idx is None:
                continue
            weight_boost = 2.2 if feat.startswith("w:") else (1.8 if feat.startswith("b:") else 0.65)
            val = (1.0 + math.log(tf)) * idf[idx] * weight_boost
            vec[idx] = val
            norm_sq += val * val
        if norm_sq > 0:
            inv_norm = 1.0 / math.sqrt(norm_sq)
            unit_vec = {str(idx): round(val * inv_norm, 4) for idx, val in vec.items()}
            exemplars.append([intent, unit_vec])
            for idx, val in vec.items():
                intent_sums[intent][idx] += val * inv_norm

    centroids: Dict[str, Dict[str, float]] = {}
    for intent, sum_vec in intent_sums.items():
        norm_sq = sum(v * v for v in sum_vec.values())
        if norm_sq <= 0:
            continue
        inv_norm = 1.0 / math.sqrt(norm_sq)
        top_items = sorted(sum_vec.items(), key=lambda kv: kv[1], reverse=True)[:220]
        top_norm_sq = sum((v * inv_norm) ** 2 for _, v in top_items)
        scale = 1.0 / math.sqrt(top_norm_sq) if top_norm_sq > 0 else inv_norm
        centroids[intent] = {str(idx): round(v * inv_norm * scale, 5) for idx, v in top_items}

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    artifact = {
        "version": "2.0",
        "num_intents": len(centroids),
        "num_training_samples": n_docs,
        "vocab": vocab,
        "idf": [round(x, 5) for x in idf],
        "centroids": centroids,
        "exemplars": exemplars,
    }
    MODEL_PATH.write_text(json.dumps(artifact, ensure_ascii=False), encoding="utf-8")

    # Quick evaluation on natural spoken ChatGPT-style test queries
    eval_cases = [
        ("hello", "smalltalk:greeting"),
        ("how are you doing", "smalltalk:how_are_you"),
        ("my head is paining a lot", "symptom:headache"),
        ("ತಲೆ ನೋವು ಬರುತ್ತಿದೆ", "symptom:headache"),
        ("which tablet should i take", "followup:tablet"),
        ("any side effects", "followup:side_effects"),
        ("what home remedy helps", "followup:solutions"),
        ("tell me about dolo tablet", "medicine:paracetamol"),
        ("what is metformin used for", "medicine:metformin"),
        ("how to control high blood sugar", "disease:diabetes_type2"),
        ("what to do for dengue", "disease:dengue"),
        ("burning sensation when passing urine", "disease:uti"),
        ("i cannot sleep at night", "disease:insomnia"),
        ("nearest pharmacy", "service:finder"),
    ]
    model = VoiceNLUModel(MODEL_PATH)
    correct = 0
    for query, expected in eval_cases:
        pred = model.predict(query)
        if pred and pred[0] == expected:
            correct += 1
    acc = correct / len(eval_cases)
    print(
        f"Trained AB Healthcare Voice NLU Model: {n_docs} utterances, "
        f"{len(centroids)} intents, eval accuracy {correct}/{len(eval_cases)} ({acc:.0%})."
    )
    return {"samples": n_docs, "intents": len(centroids), "eval_accuracy": acc}


if __name__ == "__main__":
    train_and_save()
