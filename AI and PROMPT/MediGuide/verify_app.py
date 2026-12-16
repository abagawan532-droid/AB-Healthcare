"""
Automated verification tests for MediGuide – Healthcare Assistance Chatbot.
"""

from __future__ import annotations

import io
from pathlib import Path

import pymupdf

import app as mediguide_app


def _make_sample_pdf_bytes(text: str) -> bytes:
    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text((72, 72), text)
    pdf_bytes = doc.tobytes()
    doc.close()
    return pdf_bytes


def run_verification() -> None:
    mediguide_app.init_db()
    client = mediguide_app.app.test_client()
    assert client.delete("/api/history").status_code == 200

    # 1. Home page & Status
    res = client.get("/")
    assert res.status_code == 200
    assert b"AB Healthcare" in res.data

    status = client.get("/api/status").get_json()
    assert status["app"] == "AB Healthcare"
    assert status["voice_nlu_loaded"] is True
    assert status["voice_nlu_intents"] >= 120
    assert status["pymupdf_available"] is True
    assert status["diseases_count"] >= 50
    assert status["medicines_count"] >= 50
    assert set(status["supported_languages"]) == {"en", "kn", "hi"}

    # 2. Emergency Red-Flag Interception (English + Hindi + Kannada)
    for emergency_msg, lang in [
        ("I have severe chest pain and difficulty breathing", "en"),
        ("मुझे सीने में दर्द और सांस लेने में तकलीफ हो रही है", "hi"),
        ("ನನಗೆ ಎದೆ ನೋವು ಮತ್ತು ಉಸಿರಾಡಲು ಕಷ್ಟ ಆಗುತ್ತಿದೆ", "kn"),
    ]:
        r = client.post(
            "/api/chat",
            json={"message": emergency_msg, "language": lang, "save_history": False},
        )
        assert r.status_code == 200
        data = r.get_json()
        assert data["is_emergency"] is True
        assert data["category"] == "emergency"
        assert data["conversation_id"] is None

    # 3. Diseases & Care Solutions Directory + Chatbot Lookup
    dis_res = client.get("/api/diseases?language=en").get_json()
    assert dis_res["total"] >= 45
    assert len(dis_res["categories"]) == 8

    dengue_filter = client.get("/api/diseases?q=dengue").get_json()
    assert dengue_filter["total"] >= 1
    assert len(dengue_filter["diseases"][0]["care_solutions"]) >= 2

    r_dis_chat = client.post(
        "/api/chat",
        json={"message": "Tell me about Type 2 Diabetes and its solution", "language": "en", "save_history": False},
    )
    assert r_dis_chat.status_code == 200
    d_dis = r_dis_chat.get_json()
    assert d_dis["category"] == "disease"
    assert "Care & Lifestyle Solutions" in d_dis["reply"]

    # 4. Symptom & Medicine Information
    r_sym = client.post(
        "/api/chat",
        json={"message": "I have mild fever", "language": "en", "save_history": False},
    )
    assert r_sym.status_code == 200
    assert "Fever" in r_sym.get_json()["reply"]

    r_med = client.post(
        "/api/chat",
        json={"message": "Tell me about Paracetamol", "language": "kn", "save_history": True},
    )
    assert r_med.status_code == 200
    conv_id = r_med.get_json()["conversation_id"]
    assert conv_id is not None

    # 5. Catalog Endpoints (including 55+ Tablets & Medicines)
    assert len(client.get("/api/symptoms?language=hi").get_json()["symptoms"]) >= 5
    meds_all = client.get("/api/medicines").get_json()
    assert meds_all["total"] >= 50
    assert len(meds_all["categories"]) == 10
    assert len(client.get("/api/medicines?q=dolo").get_json()["medicines"]) >= 1
    assert len(client.get("/api/medicines?q=pantoprazole").get_json()["medicines"]) == 1
    assert len(client.get("/api/services?type=pharmacy").get_json()["services"]) >= 1

    # Verify word-boundary medicine matching doesn't misfire on 'pain' vs brand 'Pan'
    r_pain = client.post(
        "/api/chat",
        json={"message": "I have lower back pain", "language": "en", "save_history": False},
    )
    assert r_pain.status_code == 200
    assert r_pain.get_json()["category"] == "disease"

    r_tab = client.post(
        "/api/chat",
        json={"message": "Tell me about Pantoprazole tablet", "language": "en", "save_history": False},
    )
    assert r_tab.status_code == 200
    assert r_tab.get_json()["category"] == "medicine"

    # Verify Hindi & Kannada spoken voice query aliases
    r_hi_voice = client.post(
        "/api/chat",
        json={"message": "पारासिटामोल के बारे में बताइए", "language": "hi", "save_history": False},
    )
    assert r_hi_voice.status_code == 200
    assert r_hi_voice.get_json()["category"] == "medicine"

    r_kn_voice = client.post(
        "/api/chat",
        json={"message": "ಮಧುಮೇಹ ಬಗ್ಗೆ ಮಾಹಿತಿ ನೀಡಿ", "language": "kn", "save_history": False},
    )
    assert r_kn_voice.status_code == 200
    assert r_kn_voice.get_json()["category"] == "disease"

    # Verify natural ChatGPT-style greeting & no false tablet matches on filler/echo phrases
    for msg in ["hi", "hello", "how are you", "I didn't say anything", "today I am fine"]:
        r_hi = client.post(
            "/api/chat",
            json={"message": msg, "language": "en", "save_history": False},
        )
        assert r_hi.status_code == 200
        d_hi = r_hi.get_json()
        assert d_hi["category"] == "general", f"False match on '{msg}': {d_hi['category']}"
        assert d_hi["suggested_tablets"] == []
        assert "Medical Disclaimer" not in d_hi["reply"]

    r_fuzzy = client.post(
        "/api/chat",
        json={"message": "my head is hurting badly", "language": "en", "save_history": False},
    )
    assert r_fuzzy.status_code == 200
    assert "Paracetamol" in r_fuzzy.get_json()["reply"]

    # Verify direct symptom + solution + suggested tablet chips (EN / HI / KN)
    for query, lang in [
        ("head pain", "en"),
        ("सिर दर्द", "hi"),
        ("ತಲೆ ನೋವು", "kn"),
    ]:
        r_hp = client.post(
            "/api/chat",
            json={"message": query, "language": lang, "save_history": False},
        )
        assert r_hp.status_code == 200
        d_hp = r_hp.get_json()
        tablet_ids = {t["id"] for t in d_hp["suggested_tablets"]}
        assert "paracetamol" in tablet_ids
        assert "Paracetamol" in d_hp["reply"]

    # Verify full Kannada localization across chat, symptoms, diseases, tablets, and services
    r_kn_hp = client.post(
        "/api/chat",
        json={"message": "head pain", "language": "kn", "save_history": False},
    )
    assert r_kn_hp.status_code == 200
    d_kn_hp = r_kn_hp.get_json()
    assert "ತಲೆನೋವು" in d_kn_hp["reply"]
    assert "ಸುರಕ್ಷಿತ ಆರೈಕೆ" in d_kn_hp["reply"]
    assert "ಪ್ಯಾರಾಸಿಟಮಾಲ್" in d_kn_hp["reply"]
    assert "ಪ್ಯಾರಾಸಿಟಮಾಲ್" in d_kn_hp["suggested_tablets"][0]["name"]

    kn_diseases = client.get("/api/diseases?language=kn").get_json()["diseases"]
    assert len(kn_diseases) == 52
    assert all(
        any("\u0c80" <= ch <= "\u0cff" for ch in (d["overview"] + d["name"]))
        for d in kn_diseases
    ), "Every disease must have Kannada translation"

    kn_meds = client.get("/api/medicines?language=kn").get_json()["medicines"]
    assert len(kn_meds) == 58
    assert all(
        any("\u0c80" <= ch <= "\u0cff" for ch in (m["uses"] + m["name"]))
        for m in kn_meds
    ), "Every tablet/medicine must have Kannada translation"

    kn_services = client.get("/api/services?language=kn").get_json()["services"]
    assert len(kn_services) >= 8
    assert "ಆಸ್ಪತ್ರೆ" in kn_services[0]["name"]

    # Verify trained ChatGPT-style Multi-Turn Follow-ups & NLU intent handling
    t1 = client.post(
        "/api/chat",
        json={"message": "I have head pain", "language": "en", "save_history": False},
    ).get_json()
    assert t1["active_topic"] == {"type": "symptom", "id": "headache"}
    assert bool(t1.get("voice_summary"))

    t2 = client.post(
        "/api/chat",
        json={
            "message": "which tablet should i take",
            "language": "en",
            "save_history": False,
            "context": {"last_topic": t1["active_topic"]},
        },
    ).get_json()
    assert t2["category"] == "medicine"
    assert "Paracetamol" in t2["reply"]

    t3 = client.post(
        "/api/chat",
        json={
            "message": "any side effects",
            "language": "en",
            "save_history": False,
            "context": {"last_topic": t1["active_topic"]},
        },
    ).get_json()
    assert "side effects" in t3["reply"].lower() or "well-tolerated" in t3["reply"].lower()

    # Verify trained NLU handles natural ChatGPT-style phrasings
    r_nlu = client.post(
        "/api/chat",
        json={"message": "burning sensation when passing urine", "language": "en", "save_history": False},
    ).get_json()
    assert r_nlu["active_topic"] == {"type": "disease", "id": "uti"}

    r_nlu_kn = client.post(
        "/api/chat",
        json={"message": "which tablet should i take", "language": "kn", "save_history": False, "context": {"last_topic": {"type": "symptom", "id": "headache"}}},
    ).get_json()
    assert "ಪ್ಯಾರಾಸಿಟಮಾಲ್" in r_nlu_kn["reply"]
    assert "ಪ್ಯಾರಾಸಿಟಮಾಲ್" in r_nlu_kn["voice_summary"]

    # 6. PyMuPDF Medical Report Upload & Privacy Cleanup
    sample_pdf = _make_sample_pdf_bytes(
        "Lab Report\nHemoglobin: 11.2 g/dL\nWBC: 7800 /uL\nFasting Glucose: 108 mg/dL\nHbA1c: 6.1 %\nTSH: 3.1 mIU/L"
    )
    r_rep = client.post(
        "/api/analyze-report",
        data={
            "language": "en",
            "allow_ai_summary": "false",
            "report_file": (io.BytesIO(sample_pdf), "sample_lab_report.pdf"),
        },
        content_type="multipart/form-data",
    )
    assert r_rep.status_code == 200
    assert len(r_rep.get_json()["findings"]) == 5
    assert list(Path(mediguide_app.UPLOAD_DIR).glob("*.pdf")) == []

    # 7. SQLite History Read & Delete Controls
    hist = client.get("/api/history").get_json()["conversations"]
    assert len(hist) == 1
    assert hist[0]["id"] == conv_id
    assert len(client.get(f"/api/history/{conv_id}").get_json()["messages"]) == 2
    assert client.delete(f"/api/history/{conv_id}").status_code == 200
    assert client.get("/api/history").get_json()["conversations"] == []

    print(
        f"ALL MEDIGUIDE VERIFICATION CHECKS PASSED "
        f"({dis_res['total']} HEALTH CONDITIONS & {meds_all['total']} TABLETS/MEDICINES READY)!"
    )


if __name__ == "__main__":
    run_verification()
