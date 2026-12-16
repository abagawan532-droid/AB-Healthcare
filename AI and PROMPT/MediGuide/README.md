# MediGuide — AI-Powered Healthcare Assistance Chatbot

MediGuide is an accessible, safety-first healthcare information assistant built with **Python**, **Flask**, **HTML/CSS/JavaScript**, **SQLite**, **PyMuPDF**, and optional **Google Gemini API** integration.

> **Medical Disclaimer:** MediGuide provides general health education only. It does **not** diagnose diseases, prescribe medicines, or recommend personalized dosages. Always consult a qualified healthcare professional for medical advice.

## Core Features

1. **50+ Health Conditions & Care Solutions (`diseases_db.py`)** — Filterable encyclopedia across 8 clinical categories (Infectious, Respiratory, Cardiovascular/Metabolic, Digestive/Liver, Blood/Endocrine/Kidney, Neurological/Mental Health, Skin/Eye/ENT, Musculoskeletal/Joint) with safe care & lifestyle solutions, medical management overview, and doctor-visit triggers.
2. **Symptom Information** — Explains common symptoms, non-diagnostic possibilities, self-care measures, and when to seek medical care.
3. **Medicine Information** — Provides trusted reference summaries (WHO / CDSCO / NHP aligned) covering common uses, precautions, and side effects without personalized dosing.
4. **Medical Report Understanding (`pymupdf`)** — Extracts text from uploaded PDF lab reports (or pasted values), identifies common markers, and deletes uploaded PDFs immediately after extraction.
5. **Healthcare Service Finder** — Filterable directory of Emergency Rooms, GP Clinics, Pharmacies, Diagnostic Labs, Specialists, and Tele-MANAS (`14416`).
6. **Multilingual Support** — English (`en`), ಕನ್ನಡ (`kn`), and हिन्दी (`hi`).
7. **Consent-Gated SQLite Chat History & Emergency Red-Flag Interceptor**.

## Quick Start

Double-click **`run.bat`** or run `python app.py` inside `MediGuide/`, then open `http://127.0.0.1:5050`.
