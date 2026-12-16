"""
MediGuide – AI-Powered Healthcare Assistance Chatbot (Flask Backend)
"""

from __future__ import annotations

import os
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from flask import Flask, jsonify, render_template, request
from werkzeug.utils import secure_filename

try:
    import pymupdf
except ImportError:  # pragma: no cover
    try:
        import fitz as pymupdf
    except ImportError:
        pymupdf = None

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover
    load_dotenv = None

try:
    from google import genai
    from google.genai import types as genai_types
except ImportError:  # pragma: no cover
    genai = None
    genai_types = None

from mediguide_core import (
    DISCLAIMERS,
    DISEASE_CATEGORIES,
    DISEASES_DB,
    EMERGENCY_RESPONSE_TEMPLATES,
    HEALTHCARE_SERVICES,
    MEDICINE_CATEGORIES,
    MEDICINE_DB,
    SUPPORTED_LANGUAGES,
    SYMPTOM_KB,
    detect_emergency,
    generate_offline_response,
    localize_disease,
    localize_lab_finding,
    localize_medicine,
    localize_service,
    localize_symptom,
    parse_lab_report_text,
    _VOICE_NLU,
)

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"
DB_PATH = BASE_DIR / "mediguide.db"
ENV_PATH = BASE_DIR / ".env"

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


def _load_env_file(path: Path) -> None:
    if load_dotenv is not None:
        load_dotenv(dotenv_path=path)
        return
    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


_load_env_file(ENV_PATH)

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024


def get_db_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db() -> None:
    with get_db_connection() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS conversations (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                language TEXT NOT NULL DEFAULT 'en',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id TEXT NOT NULL,
                role TEXT NOT NULL CHECK(role IN ('user', 'assistant')),
                content TEXT NOT NULL,
                category TEXT DEFAULT 'general',
                is_emergency INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL,
                FOREIGN KEY (conversation_id) REFERENCES conversations(id) ON DELETE CASCADE
            );
            """
        )


init_db()


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def _save_chat_turn(
    conversation_id: Optional[str],
    language: str,
    user_message: str,
    assistant_reply: str,
    category: str,
    is_emergency: bool,
) -> str:
    conv_id = (conversation_id or "").strip() or str(uuid.uuid4())
    now = _utc_now()
    title = (user_message.strip()[:52] + "...") if len(user_message.strip()) > 52 else user_message.strip()
    if not title:
        title = "AB Healthcare Consultation"

    with get_db_connection() as conn:
        existing = conn.execute("SELECT id FROM conversations WHERE id = ?", (conv_id,)).fetchone()
        if existing is None:
            conn.execute(
                "INSERT INTO conversations (id, title, language, created_at, updated_at) VALUES (?, ?, ?, ?, ?)",
                (conv_id, title, language, now, now),
            )
        else:
            conn.execute(
                "UPDATE conversations SET updated_at = ?, language = ? WHERE id = ?",
                (now, language, conv_id),
            )

        conn.execute(
            "INSERT INTO messages (conversation_id, role, content, category, is_emergency, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (conv_id, "user", user_message, category, int(is_emergency), now),
        )
        conn.execute(
            "INSERT INTO messages (conversation_id, role, content, category, is_emergency, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (conv_id, "assistant", assistant_reply, category, int(is_emergency), now),
        )
    return conv_id


LANGUAGE_NAMES = {"en": "English", "kn": "Kannada", "hi": "Hindi"}


def _has_valid_gemini_key() -> bool:
    key = os.getenv("GEMINI_API_KEY", "").strip()
    return bool(key) and key != "your_gemini_api_key_here" and genai is not None


def _build_safety_system_prompt(lang: str) -> str:
    lang_label = LANGUAGE_NAMES.get(lang, "English")
    return (
        "You are AB Healthcare, a responsible, empathetic healthcare information assistant. "
        f"Respond clearly in {lang_label}. "
        "Follow these strict safety rules:\n"
        "1. NEVER claim to diagnose any disease or condition.\n"
        "2. NEVER prescribe medicines or give personalized dosage schedules.\n"
        "3. Provide general, evidence-aligned health information referencing trusted public health concepts (WHO, NHP, CDSCO).\n"
        "4. Always state clearly when users should consult a qualified doctor, pharmacist, or emergency service.\n"
        "5. Keep answers well-structured with concise bullet points and plain language."
    )


def _call_gemini(prompt: str, lang: str) -> Optional[str]:
    if not _has_valid_gemini_key():
        return None
    try:
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY", "").strip())
        model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip() or "gemini-2.5-flash"
        config = None
        if genai_types is not None:
            config = genai_types.GenerateContentConfig(
                system_instruction=_build_safety_system_prompt(lang),
                temperature=0.3,
            )
        response = client.models.generate_content(
            model=model_name,
            contents=prompt,
            config=config,
        )
        text = getattr(response, "text", None)
        return text.strip() if text else None
    except Exception:
        return None


@app.route("/")
def index() -> str:
    return render_template("index.html")


@app.route("/api/status", methods=["GET"])
def api_status():
    return jsonify(
        {
            "app": "AB Healthcare",
            "ai_mode": "Gemini AI" if _has_valid_gemini_key() else "Trained Voice NLU + Clinical Engine",
            "gemini_configured": _has_valid_gemini_key(),
            "pymupdf_available": pymupdf is not None,
            "supported_languages": list(SUPPORTED_LANGUAGES),
            "diseases_count": len(DISEASES_DB),
            "medicines_count": len(MEDICINE_DB),
            "voice_nlu_loaded": _VOICE_NLU.loaded,
            "voice_nlu_intents": len(_VOICE_NLU.centroids),
            "voice_nlu_samples": _VOICE_NLU.num_training_samples,
        }
    )


@app.route("/api/chat", methods=["POST"])
def api_chat():
    payload = request.get_json(silent=True) or {}
    message = str(payload.get("message", "")).strip()
    lang = str(payload.get("language", "en")).strip().lower()
    if lang not in SUPPORTED_LANGUAGES:
        lang = "en"
    save_history = bool(payload.get("save_history", False))
    conversation_id = payload.get("conversation_id")
    context = payload.get("context") if isinstance(payload.get("context"), dict) else None

    if not message:
        return jsonify({"error": "Please enter a health question or symptom description."}), 400

    emergency = detect_emergency(message)
    if emergency is not None:
        template = EMERGENCY_RESPONSE_TEMPLATES.get(lang, EMERGENCY_RESPONSE_TEMPLATES["en"])
        actions_md = "\n".join(f"- {a}" for a in template["actions"])
        reasons_str = ", ".join(emergency["reasons"])
        reply_text = (
            f"## {template['title']}\n\n"
            f"{template['summary']}\n\n"
            f"**Detected Indicators:** {reasons_str}\n\n"
            f"**Immediate Steps:**\n{actions_md}"
        )
        saved_conv_id = None
        if save_history:
            saved_conv_id = _save_chat_turn(
                conversation_id, lang, message, reply_text, "emergency", True
            )
        return jsonify(
            {
                "is_emergency": True,
                "emergency_alert": {
                    "title": template["title"],
                    "summary": template["summary"],
                    "reasons": emergency["reasons"],
                    "actions": template["actions"],
                },
                "reply": reply_text,
                "category": "emergency",
                "source": "AB Healthcare Emergency Safety Interceptor",
                "disclaimer": DISCLAIMERS[lang],
                "conversation_id": saved_conv_id,
            }
        )

    suggested_tablets = []
    auto_navigate_tab = None
    active_topic = None
    voice_summary = None

    # Include recent conversation turns for Gemini multi-turn ChatGPT continuity
    gemini_prompt = message
    if context and isinstance(context.get("recent_turns"), list) and context["recent_turns"]:
        history_lines = "\n".join(
            f"{t.get('role', 'user')}: {str(t.get('content', ''))[:240]}"
            for t in context["recent_turns"][-4:]
        )
        gemini_prompt = f"Conversation context:\n{history_lines}\n\nUser: {message}"

    gemini_reply = _call_gemini(gemini_prompt, lang)
    offline_match = generate_offline_response(message, lang, context=context)
    if gemini_reply:
        reply_text = gemini_reply
        category = "ai_assistant"
        source = "Gemini AI"
        suggested_tablets = offline_match.get("suggested_tablets", [])
        auto_navigate_tab = offline_match.get("auto_navigate_tab")
        active_topic = offline_match.get("active_topic")
        voice_summary = gemini_reply
    else:
        reply_text = offline_match["reply"]
        category = offline_match["category"]
        source = offline_match["source"]
        suggested_tablets = offline_match.get("suggested_tablets", [])
        auto_navigate_tab = offline_match.get("auto_navigate_tab")
        active_topic = offline_match.get("active_topic")
        voice_summary = offline_match.get("voice_summary") or reply_text

    saved_conv_id = None
    if save_history:
        saved_conv_id = _save_chat_turn(
            conversation_id, lang, message, reply_text, category, False
        )

    return jsonify(
        {
            "is_emergency": False,
            "reply": reply_text,
            "voice_summary": voice_summary,
            "category": category,
            "source": source,
            "disclaimer": DISCLAIMERS[lang],
            "conversation_id": saved_conv_id,
            "suggested_tablets": suggested_tablets,
            "active_topic": active_topic,
            "auto_navigate_tab": auto_navigate_tab,
        }
    )


@app.route("/api/symptoms", methods=["GET"])
def api_symptoms():
    query = request.args.get("q", "").strip().lower()
    lang = request.args.get("language", "en").strip().lower()
    if lang not in SUPPORTED_LANGUAGES:
        lang = "en"

    results = []
    for item in SYMPTOM_KB:
        loc = localize_symptom(item, lang)
        haystack = " ".join([loc["name"], item["name"]["en"], loc["overview"]] + item["keywords"]).lower()
        if not query or query in haystack:
            results.append(loc)
    return jsonify({"symptoms": results, "disclaimer": DISCLAIMERS[lang]})


@app.route("/api/diseases", methods=["GET"])
def api_diseases():
    query = request.args.get("q", "").strip().lower()
    category = request.args.get("category", "").strip().lower()
    lang = request.args.get("language", "en").strip().lower()
    if lang not in SUPPORTED_LANGUAGES:
        lang = "en"

    results = []
    for item in DISEASES_DB:
        if category and category != "all" and category != item["category"].lower():
            continue
        loc = localize_disease(item, lang)
        haystack = " ".join(
            [
                loc["name"],
                item["name"]["en"],
                loc["category"],
                loc["overview"],
                item["overview"],
                *item["keywords"],
                *loc["common_symptoms"],
                *loc["care_solutions"],
            ]
        ).lower()
        if not query or query in haystack:
            results.append(loc)
    return jsonify(
        {
            "diseases": results,
            "categories": DISEASE_CATEGORIES,
            "total": len(results),
            "disclaimer": DISCLAIMERS[lang],
        }
    )


@app.route("/api/medicines", methods=["GET"])
def api_medicines():
    query = request.args.get("q", "").strip().lower()
    category = request.args.get("category", "").strip().lower()
    lang = request.args.get("language", "en").strip().lower()
    if lang not in SUPPORTED_LANGUAGES:
        lang = "en"

    results = []
    for med in MEDICINE_DB:
        if category and category != "all" and category != med["category"].lower():
            continue
        loc = localize_medicine(med, lang)
        haystack = " ".join(
            [
                med["name"],
                loc["name"],
                med["category"],
                loc["category"],
                loc["dosage_form"],
                loc["rx_status"],
                med["uses"],
                loc["uses"],
            ]
            + med["common_brands"]
        ).lower()
        if not query or query in haystack:
            results.append(loc)
    return jsonify(
        {
            "medicines": results,
            "categories": MEDICINE_CATEGORIES,
            "total": len(results),
            "disclaimer": DISCLAIMERS[lang],
        }
    )


@app.route("/api/services", methods=["GET"])
def api_services():
    query = request.args.get("q", "").strip().lower()
    service_type = request.args.get("type", "").strip().lower()
    lang = request.args.get("language", "en").strip().lower()
    if lang not in SUPPORTED_LANGUAGES:
        lang = "en"

    results = []
    for svc in HEALTHCARE_SERVICES:
        if service_type and service_type != "all" and service_type not in svc["type"].lower():
            continue
        loc = localize_service(svc, lang)
        haystack = " ".join(
            [svc["name"], loc["name"], svc["type"], loc["type"], svc["when_to_visit"], loc["when_to_visit"]] + svc["keywords"]
        ).lower()
        if not query or query in haystack:
            results.append(loc)
    return jsonify({"services": results})


@app.route("/api/analyze-report", methods=["POST"])
def api_analyze_report():
    lang = request.form.get("language", "en").strip().lower()
    if lang not in SUPPORTED_LANGUAGES:
        lang = "en"
    allow_ai_summary = request.form.get("allow_ai_summary", "false").lower() == "true"
    pasted_text = request.form.get("report_text", "").strip()

    extracted_text = pasted_text
    filename_label = "Pasted Report Text"

    uploaded_file = request.files.get("report_file")
    if uploaded_file and uploaded_file.filename:
        safe_name = secure_filename(uploaded_file.filename)
        if not safe_name.lower().endswith(".pdf"):
            return jsonify({"error": "Only PDF medical reports (.pdf) are supported for file upload."}), 400
        if pymupdf is None:
            return jsonify({"error": "PyMuPDF is not installed on the server."}), 500

        temp_path = UPLOAD_DIR / f"{uuid.uuid4().hex}_{safe_name}"
        try:
            uploaded_file.save(temp_path)
            doc = pymupdf.open(str(temp_path))
            pages_text = [page.get_text("text") for page in doc]
            doc.close()
            extracted_text = "\n".join(pages_text).strip()
            filename_label = safe_name
        except Exception as exc:
            return jsonify({"error": f"Could not read PDF report: {exc}"}), 400
        finally:
            if temp_path.exists():
                try:
                    temp_path.unlink()
                except OSError:
                    pass

    if not extracted_text:
        return jsonify({"error": "Please upload a readable PDF medical report or paste lab values."}), 400

    raw_findings = parse_lab_report_text(extracted_text)
    findings = [localize_lab_finding(f, lang) for f in raw_findings]

    ai_summary = None
    if allow_ai_summary and _has_valid_gemini_key():
        prompt = (
            "Explain the medical terms and laboratory values in this report excerpt in simple, patient-friendly language. "
            "Do NOT diagnose any condition or prescribe any medicine. Advise reviewing the report with a physician.\n\n"
            f"Report Text (truncated to 3000 chars):\n{extracted_text[:3000]}"
        )
        ai_summary = _call_gemini(prompt, lang)

    if not ai_summary:
        if findings:
            abnormal_count = sum(1 for f in raw_findings if f["status"] != "Typical Range")
            if lang == "kn":
                ai_summary = (
                    f"{len(findings)} ಲ್ಯಾಬ್ ಪರೀಕ್ಷಾ ಮೌಲ್ಯಗಳು ಪತ್ತೆಯಾಗಿವೆ "
                    f"({abnormal_count} ಸಾಮಾನ್ಯ ಮಟ್ಟಕ್ಕಿಂತ ಭಿನ್ನವಾಗಿವೆ). "
                    "ಕೆಳಗಿನ ವಿವರಣೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಸಂಪೂರ್ಣ ವರದಿಯನ್ನು ನಿಮ್ಮ ವೈದ್ಯರಿಗೆ ತೋರಿಸಿ."
                )
            else:
                ai_summary = (
                    f"Detected {len(findings)} recognized lab marker(s) "
                    f"({abnormal_count} outside typical general adult reference ranges). "
                    "Review the marker-by-marker explanations below and share your complete report with your doctor, "
                    "since individual lab ranges depend on age, sex, and clinical context."
                )
        else:
            if lang == "kn":
                ai_summary = "ವರದಿಯಿಂದ ಪಠ್ಯವನ್ನು ತೆಗೆಯಲಾಗಿದೆ, ಆದರೆ ಪ್ರಮಾಣಿತ ಸಂಖ್ಯಾತ್ಮಕ ಮೌಲ್ಯಗಳು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಹೊಂದಾಣಿಕೆಯಾಗಲಿಲ್ಲ. ದಯವಿಟ್ಟು ನಿರ್ದಿಷ್ಟ ಪರೀಕ್ಷಾ ಮೌಲ್ಯಗಳನ್ನು ಪೇಸ್ಟ್ ಮಾಡಿ."
            else:
                ai_summary = (
                    "Text was extracted from your report, but no standard numeric lab markers matched automatically. "
                    "You can paste specific test lines (for example: 'Hemoglobin 12.8, Fasting Glucose 105, TSH 3.2') "
                    "or ask about individual medical terms in the AB Healthcare chat."
                )

    preview_excerpt = extracted_text[:1200] + ("..." if len(extracted_text) > 1200 else "")
    return jsonify(
        {
            "source_file": filename_label,
            "extracted_preview": preview_excerpt,
            "findings": findings,
            "summary": ai_summary,
            "disclaimer": DISCLAIMERS[lang],
        }
    )


@app.route("/api/history", methods=["GET"])
def api_history_list():
    with get_db_connection() as conn:
        rows = conn.execute(
            """
            SELECT c.id, c.title, c.language, c.created_at, c.updated_at,
                   COUNT(m.id) AS message_count
            FROM conversations c
            LEFT JOIN messages m ON m.conversation_id = c.id
            GROUP BY c.id
            ORDER BY c.updated_at DESC
            """
        ).fetchall()
    return jsonify({"conversations": [dict(r) for r in rows]})


@app.route("/api/history/<conv_id>", methods=["GET"])
def api_history_detail(conv_id: str):
    with get_db_connection() as conn:
        conv = conn.execute(
            "SELECT id, title, language, created_at, updated_at FROM conversations WHERE id = ?",
            (conv_id,),
        ).fetchone()
        if conv is None:
            return jsonify({"error": "Conversation not found."}), 404
        msgs = conn.execute(
            "SELECT id, role, content, category, is_emergency, created_at FROM messages WHERE conversation_id = ? ORDER BY id ASC",
            (conv_id,),
        ).fetchall()
    return jsonify({"conversation": dict(conv), "messages": [dict(m) for m in msgs]})


@app.route("/api/history/<conv_id>", methods=["DELETE"])
def api_history_delete_one(conv_id: str):
    with get_db_connection() as conn:
        cur = conn.execute("DELETE FROM conversations WHERE id = ?", (conv_id,))
        if cur.rowcount == 0:
            return jsonify({"error": "Conversation not found."}), 404
    return jsonify({"deleted": True, "conversation_id": conv_id})


@app.route("/api/history", methods=["DELETE"])
def api_history_clear_all():
    with get_db_connection() as conn:
        conn.execute("DELETE FROM conversations")
    return jsonify({"cleared": True})


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5050"))
    debug_mode = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="127.0.0.1", port=port, debug=debug_mode)
