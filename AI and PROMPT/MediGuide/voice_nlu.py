"""
Lightweight Runtime Inference Engine for AB Healthcare's Trained Voice NLU Model.
Loads models/voice_nlu_model.json and classifies natural spoken/typed queries
into intents (symptoms, diseases, medicines, follow-up questions, small-talk, services).
"""

from __future__ import annotations

import json
import math
import re
from collections import Counter
from pathlib import Path
from typing import Dict, List, Optional, Tuple

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_MODEL_PATH = BASE_DIR / "models" / "voice_nlu_model.json"

STOP_TOKENS = {
    "i", "me", "my", "am", "is", "are", "was", "were", "have", "has", "had",
    "do", "does", "did", "can", "could", "should", "would", "will", "the",
    "a", "an", "and", "or", "to", "of", "in", "on", "with", "for", "this",
    "that", "it", "please", "tell", "about", "what", "which", "how", "why",
    "want", "need", "feel", "feeling", "get", "getting", "give", "take",
    "lot", "very", "really", "much", "badly", "helps", "help", "something",
}


def extract_features(text: str) -> List[str]:
    """Extract word unigrams, word bigrams, and char 3-4-grams for robust voice NLU."""
    cleaned = re.sub(r"[^\w\s\u0900-\u097F\u0C80-\u0CFF]", " ", (text or "").lower()).strip()
    if not cleaned:
        return []
    words = [w for w in cleaned.split() if len(w) > 1 and w not in STOP_TOKENS]
    if not words:
        words = cleaned.split()

    feats: List[str] = [f"w:{w}" for w in words]
    for i in range(len(words) - 1):
        feats.append(f"b:{words[i]}_{words[i + 1]}")
    joined = " ".join(words)
    if len(joined) >= 3:
        for n in (3, 4):
            for i in range(len(joined) - n + 1):
                gram = joined[i : i + n]
                if " " not in gram:
                    feats.append(f"c:{gram}")
    return feats


class VoiceNLUModel:
    """Hybrid TF-IDF Centroid + Exemplar cosine-similarity classifier."""

    def __init__(self, model_path: Path = DEFAULT_MODEL_PATH) -> None:
        self.model_path = model_path
        self.vocab: Dict[str, int] = {}
        self.idf: List[float] = []
        self.centroids: Dict[str, Dict[int, float]] = {}
        self.exemplars: List[Tuple[str, Dict[int, float]]] = []
        self.num_training_samples: int = 0
        self.loaded: bool = False
        self.load()

    def load(self) -> None:
        if not self.model_path.exists():
            self.loaded = False
            return
        data = json.loads(self.model_path.read_text(encoding="utf-8"))
        self.vocab = data.get("vocab", {})
        self.idf = data.get("idf", [])
        raw_centroids = data.get("centroids", {})
        self.centroids = {
            intent: {int(k): float(v) for k, v in vec.items()}
            for intent, vec in raw_centroids.items()
        }
        self.exemplars = [
            (item[0], {int(k): float(v) for k, v in item[1].items()})
            for item in data.get("exemplars", [])
        ]
        self.num_training_samples = int(data.get("num_training_samples", 0))
        self.loaded = bool(self.centroids)

    def predict(self, text: str, min_confidence: float = 0.34) -> Optional[Tuple[str, float]]:
        if not self.loaded or not text:
            return None
        feats = extract_features(text)
        if not feats:
            return None

        counts = Counter(feats)
        q_vec: Dict[int, float] = {}
        norm_sq = 0.0
        for feat, tf in counts.items():
            idx = self.vocab.get(feat)
            if idx is None:
                continue
            boost = 2.2 if feat.startswith("w:") else (1.8 if feat.startswith("b:") else 0.65)
            val = (1.0 + math.log(tf)) * self.idf[idx] * boost
            q_vec[idx] = val
            norm_sq += val * val

        if norm_sq <= 0:
            return None
        inv_norm = 1.0 / math.sqrt(norm_sq)
        q_unit = {idx: val * inv_norm for idx, val in q_vec.items()}

        max_ex_by_intent: Dict[str, float] = {}
        for intent, e_vec in self.exemplars:
            sim = sum(q_unit[idx] * e_val for idx, e_val in e_vec.items() if idx in q_unit)
            if sim > max_ex_by_intent.get(intent, 0.0):
                max_ex_by_intent[intent] = sim

        best_intent: Optional[str] = None
        best_score = 0.0
        for intent, c_vec in self.centroids.items():
            c_sim = sum(q_unit[idx] * c_val for idx, c_val in c_vec.items() if idx in q_unit)
            e_sim = max_ex_by_intent.get(intent, 0.0)
            combined = 0.35 * c_sim + 0.65 * e_sim
            if combined > best_score:
                best_score = combined
                best_intent = intent

        if best_intent is None or best_score < min_confidence:
            return None
        return best_intent, round(best_score, 4)
