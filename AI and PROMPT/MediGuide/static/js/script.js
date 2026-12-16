/**
 * MediGuide Frontend Interactive Controller
 */

const I18N = {
    en: {
        disclaimer:
            "AB Healthcare provides general health education only. It does NOT diagnose diseases, prescribe medicines, or recommend personalized dosages.",
        brandSubtitle: "Clinical Assistance Chatbot",
        nav_chat: "Chatbot & Home",
        nav_diseases: "Diseases & Solutions",
        nav_symptoms: "Symptom Guide",
        nav_medicines: "Medicine Info",
        nav_reports: "Report Analyzer",
        nav_services: "Service Finder",
        history_title: "Chat History (SQLite)",
        new_chat: "+ New",
        save_consent: "Save history (user consent)",
        clear_history: "Delete All History",
        chat_heading: "AB Healthcare Chat",
        chat_subheading: "Ask naturally about any symptom, health condition, tablet, or lab value.",
        card_dis_title: "Diseases & Solutions",
        card_dis_desc: "50+ conditions & safe care guidance",
        card_sym_title: "Symptom Info",
        card_sym_desc: "General explanations & care guidance",
        card_med_title: "Medicine Info",
        card_med_desc: "Trusted uses & safety precautions",
        card_rep_title: "Report Reader",
        card_rep_desc: "Upload PDF lab reports via PyMuPDF",
        card_svc_title: "Service Finder",
        card_svc_desc: "Hospitals, clinics & pharmacies",
        dis_heading: "Health Conditions & Care Solutions",
        dis_subheading: "Educational guide covering 50+ common conditions, safe home/lifestyle care solutions, medical management, and when to see a doctor.",
        send_btn: "Send",
        sym_heading: "Symptom Information Guide",
        sym_subheading: "Educational overview of common symptoms, self-care, and when to see a doctor (non-diagnostic).",
        med_heading: "Medicine Reference Guide",
        med_subheading: "Trusted uses, precautions, and side effects (WHO / CDSCO / NHP references). No dosage recommendations.",
        rep_heading: "Medical Report Analyzer (PyMuPDF)",
        rep_subheading: "Upload a PDF lab report or paste lab values for simple, non-diagnostic explanations. Uploaded files are deleted immediately after text extraction.",
        svc_heading: "Healthcare Service Finder",
        svc_subheading: "Find the appropriate healthcare facility, specialist department, pharmacy, or helpline for your situation.",
        voice_title: "Voice Assistant (EN / KN / HI)",
        auto_speak: 'Voice reply ON (say "stop" or "mute" anytime)',
        voice_cmd_btn: "🎤 Voice Command",
        stop_speak_btn: "🔇 Stop Voice",
        voice_hint: 'Silent by default. Say "Speak" to read aloud, "Stop" to stop, "Open tablets", "Switch to Kannada/Hindi", or ask anything.',
        placeholder: "Message AB Healthcare (or tap 🎤 to speak in English, ಕನ್ನಡ, or हिन्दी)...",
    },
    kn: {
        disclaimer:
            "AB Healthcare ಸಾಮಾನ್ಯ ಆರೋಗ್ಯ ಮಾಹಿತಿಯನ್ನು ಮಾತ್ರ ನೀಡುತ್ತದೆ. ಇದು ರೋಗಗಳನ್ನು ಪತ್ತೆಹಚ್ಚುವುದಿಲ್ಲ ಅಥವಾ ವೈಯಕ್ತಿಕ ಔಷಧಿ ಪ್ರಮಾಣವನ್ನು ಸೂಚಿಸುವುದಿಲ್ಲ.",
        brandSubtitle: "ಆರೋಗ್ಯ ಸಹಾಯಕ ಚಾಟ್‌ಬಾಟ್",
        nav_chat: "ಚಾಟ್‌ಬಾಟ್ ಮತ್ತು ಮುಖಪುಟ",
        nav_diseases: "ರೋಗಗಳು ಮತ್ತು ಪರಿಹಾರಗಳು",
        nav_symptoms: "ರೋಗಲಕ್ಷಣಗಳ ಮಾರ್ಗದರ್ಶಿ",
        nav_medicines: "ಔಷಧಿ ಮಾಹಿತಿ",
        nav_reports: "ವರದಿ ವಿಶ್ಲೇಷಕ",
        nav_services: "ಆರೋಗ್ಯ ಸೇವೆ ಹುಡುಕಾಟ",
        history_title: "ಚಾಟ್ ಇತಿಹಾಸ (SQLite)",
        new_chat: "+ ಹೊಸದು",
        save_consent: "ಚಾಟ್ ಇತಿಹಾಸ ಉಳಿಸಿ (ಸಮ್ಮತಿ)",
        clear_history: "ಎಲ್ಲಾ ಇತಿಹಾಸ ಅಳಿಸಿ",
        chat_heading: "AB Healthcare ಚಾಟ್",
        chat_subheading: "ಆರೋಗ್ಯ ಸಮಸ್ಯೆಗಳು, ಪರಿಹಾರಗಳು, ರೋಗಲಕ್ಷಣಗಳು, ಔಷಧಿಗಳು ಅಥವಾ ವರದಿಗಳ ಬಗ್ಗೆ ಕೇಳಿ.",
        card_dis_title: "ರೋಗಗಳು ಮತ್ತು ಪರಿಹಾರಗಳು",
        card_dis_desc: "50+ ಸಮಸ್ಯೆಗಳು ಮತ್ತು ಸುರಕ್ಷಿತ ಆರೈಕೆ",
        card_sym_title: "ರೋಗಲಕ್ಷಣ ಮಾಹಿತಿ",
        card_sym_desc: "ಸಾಮಾನ್ಯ ವಿವರಣೆ ಮತ್ತು ಆರೈಕೆ ಮಾರ್ಗದರ್ಶಿ",
        card_med_title: "ಔಷಧಿ ಮಾಹಿತಿ",
        card_med_desc: "ಉಪಯೋಗಗಳು ಮತ್ತು ಸುರಕ್ಷತಾ ಮುನ್ನೆಚ್ಚರಿಕೆಗಳು",
        card_rep_title: "ವರದಿ ಓದುಗ",
        card_rep_desc: "PyMuPDF ಮೂಲಕ PDF ವರದಿ ವಿಶ್ಲೇಷಿಸಿ",
        card_svc_title: "ಸೇವೆ ಹುಡುಕಾಟ",
        card_svc_desc: "ಆಸ್ಪತ್ರೆಗಳು, ಚಿಕಿತ್ಸಾಲಯಗಳು ಮತ್ತು ಔಷಧಾಲಯಗಳು",
        dis_heading: "ಆರೋಗ್ಯ ಸಮಸ್ಯೆಗಳು ಮತ್ತು ಆರೈಕೆ ಪರಿಹಾರಗಳು",
        dis_subheading: "50+ ಸಾಮಾನ್ಯ ಆರೋಗ್ಯ ಸ್ಥಿತಿಗಳು, ಸುರಕ್ಷಿತ ಮನೆ ಆರೈಕೆ ಪರಿಹಾರಗಳು ಮತ್ತು ವೈದ್ಯಕೀಯ ಮಾರ್ಗದರ್ಶನ.",
        send_btn: "ಕಳುಹಿಸಿ",
        sym_heading: "ರೋಗಲಕ್ಷಣಗಳ ಮಾಹಿತಿ ಮಾರ್ಗದರ್ಶಿ",
        sym_subheading: "ಸಾಮಾನ್ಯ ರೋಗಲಕ್ಷಣಗಳು ಮತ್ತು ವೈದ್ಯರನ್ನು ಯಾವಾಗ ಭೇಟಿಯಾಗಬೇಕು ಎಂಬುದರ ಶೈಕ್ಷಣಿಕ ಮಾಹಿತಿ.",
        med_heading: "ಔಷಧಿ ಉಲ್ಲೇಖ ಮಾರ್ಗದರ್ಶಿ",
        med_subheading: "ವಿಶ್ವಾಸಾರ್ಹ ಉಪಯೋಗಗಳು, ಮುನ್ನೆಚ್ಚರಿಕೆಗಳು ಮತ್ತು ಅಡ್ಡಪರಿಣಾಮಗಳು (ಪ್ರಮಾಣದ ಸಲಹೆ ಇಲ್ಲ).",
        rep_heading: "ವೈದ್ಯಕೀಯ ವರದಿ ವಿಶ್ಲೇಷಕ (PyMuPDF)",
        rep_subheading: "ಸರಳ ವಿವರಣೆಗಾಗಿ PDF ವರದಿಯನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಿ. ಪಠ್ಯ ತೆಗೆದ ನಂತರ ಫೈಲ್ ತಕ್ಷಣ ಅಳಿಸಲಾಗುತ್ತದೆ.",
        svc_heading: "ಆರೋಗ್ಯ ಸೇವೆ ಹುಡುಕಾಟ",
        svc_subheading: "ನಿಮ್ಮ ಅಗತ್ಯಕ್ಕೆ ಸೂಕ್ತವಾದ ಆಸ್ಪತ್ರೆ, ಚಿಕಿತ್ಸಾಲಯ, ಔಷಧಾಲಯ ಅಥವಾ ಸಹಾಯವಾಣಿ ಹುಡುಕಿ.",
        voice_title: "ಧ್ವನಿ ಸಹಾಯಕ (EN / KN / HI)",
        auto_speak: "ಉತ್ತರಗಳನ್ನು ಓದಿ ಹೇಳಿ (TTS)",
        voice_cmd_btn: "🎤 ಧ್ವನಿ ಆಜ್ಞೆ",
        stop_speak_btn: "🔇 ಧ್ವನಿ ನಿಲ್ಲಿಸಿ",
        voice_hint: 'ಹೇಳಿ: "ರೋಗಗಳು", "ಔಷಧಿ", "ವರದಿ", "ಆಸ್ಪತ್ರೆ", "Switch to English/Hindi" ಅಥವಾ ನಿಮ್ಮ ಪ್ರಶ್ನೆ ಕೇಳಿ.',
        placeholder: "AB Healthcare ಗೆ ಸಂದೇಶ ಕಳುಹಿಸಿ ಅಥವಾ 🎤 ಒತ್ತಿ ಮಾತನಾಡಿ...",
    },
    hi: {
        disclaimer:
            "AB Healthcare केवल सामान्य स्वास्थ्य जानकारी प्रदान करता है। यह रोगों का निदान नहीं करता और न ही व्यक्तिगत दवा की खुराक बताता है।",
        brandSubtitle: "स्वास्थ्य सहायता चैटबॉट",
        nav_chat: "चैटबॉट और होम",
        nav_diseases: "रोग और समाधान",
        nav_symptoms: "लक्षण मार्गदर्शिका",
        nav_medicines: "दवा जानकारी",
        nav_reports: "रिपोर्ट विश्लेषक",
        nav_services: "स्वास्थ्य सेवा खोजें",
        history_title: "चैट इतिहास (SQLite)",
        new_chat: "+ नया",
        save_consent: "चैट इतिहास सहेजें (सहमति)",
        clear_history: "सभी इतिहास हटाएं",
        chat_heading: "AB Healthcare चैट",
        chat_subheading: "स्वास्थ्य रोगों, देखभाल समाधान, लक्षणों, दवाइयों या रिपोर्ट के बारे में पूछें।",
        card_dis_title: "रोग और समाधान",
        card_dis_desc: "50+ रोग और सुरक्षित देखभाल मार्गदर्शन",
        card_sym_title: "लक्षण जानकारी",
        card_sym_desc: "सामान्य जानकारी और देखभाल मार्गदर्शन",
        card_med_title: "दवा जानकारी",
        card_med_desc: "विश्वसनीय उपयोग और सावधानियाँ",
        card_rep_title: "रिपोर्ट रीडर",
        card_rep_desc: "PyMuPDF से PDF लैब रिपोर्ट समझें",
        card_svc_title: "सेवा खोजक",
        card_svc_desc: "अस्पताल, क्लिनिक और फार्मेसी",
        dis_heading: "स्वास्थ्य रोग और देखभाल समाधान",
        dis_subheading: "50+ सामान्य स्वास्थ्य समस्याओं, सुरक्षित घरेलू/जीवनशैली समाधान और डॉक्टर से परामर्श की जानकारी।",
        send_btn: "भेजें",
        sym_heading: "लक्षण जानकारी मार्गदर्शिका",
        sym_subheading: "सामान्य लक्षणों, स्व-देखभाल और डॉक्टर से कब मिलें, इसकी शैक्षिक जानकारी।",
        med_heading: "दवा संदर्भ मार्गदर्शिका",
        med_subheading: "विश्वसनीय उपयोग, सावधानियाँ और दुष्प्रभाव (कोई खुराक सलाह नहीं)।",
        rep_heading: "मेडिकल रिपोर्ट विश्लेषक (PyMuPDF)",
        rep_subheading: "सरल व्याख्या के लिए PDF रिपोर्ट अपलोड करें। टेक्स्ट निकालने के बाद फ़ाइल तुरंत हटा दी जाती है।",
        svc_heading: "स्वास्थ्य सेवा खोजक",
        svc_subheading: "अपनी स्थिति के लिए उपयुक्त अस्पताल, क्लिनिक, फार्मेसी या हेल्पलाइन खोजें।",
        voice_title: "वॉइस असिस्टेंट (EN / KN / HI)",
        auto_speak: "जवाब बोलकर सुनाएं (TTS)",
        voice_cmd_btn: "🎤 वॉइस कमांड",
        stop_speak_btn: "🔇 आवाज़ बंद करें",
        voice_hint: 'बोलें: "रोग दिखाओ", "दवा दिखाओ", "रिपोर्ट", "अस्पताल", "Switch to Kannada/English" या अपना प्रश्न पूछें।',
        placeholder: "AB Healthcare को लिखें या 🎤 दबाकर हिन्दी, ಕನ್ನಡ, या English में बोलें...",
    },
};

const state = {
    language: "en",
    conversationId: null,
    categoriesLoaded: false,
    medCategoriesLoaded: false,
    isListening: false,
    continuousVoiceActive: false,
    manualStop: false,
    isSpeaking: false,
    speechCooldownUntil: 0,
    lastBotSpokenLower: "",
    lastAssistantReply:
        "Hi! I'm AB Healthcare. Ask me about any symptom, health condition, or tablet.",
    lastAssistantVoiceText:
        "Hi! I'm AB Healthcare. Ask me about any symptom, health condition, or tablet.",
    lastTopic: null,
    recentTurns: [],
    speechQueueId: 0,
    voiceMuted: false,
    recognition: null,
};

const SPEECH_LOCALES = {
    en: "en-IN",
    kn: "kn-IN",
    hi: "hi-IN",
};

const micBtn = document.getElementById("micBtn");
const sidebarMicBtn = document.getElementById("sidebarMicBtn");
const stopSpeakBtn = document.getElementById("stopSpeakBtn");
const stopListeningBtn = document.getElementById("stopListeningBtn");
const autoSpeakToggle = document.getElementById("autoSpeakToggle");
const voiceStatusBar = document.getElementById("voiceStatusBar");
const voiceStatusText = document.getElementById("voiceStatusText");
const voiceHintText = document.getElementById("voiceHintText");
const suggestedTabletBanner = document.getElementById("suggestedTabletBanner");
const suggestedBannerTitle = document.getElementById("suggestedBannerTitle");
const suggestedBannerSummary = document.getElementById("suggestedBannerSummary");

const languageSelect = document.getElementById("languageSelect");
const disclaimerText = document.getElementById("disclaimerText");
const brandSubtitle = document.getElementById("brandSubtitle");
const engineStatusText = document.getElementById("engineStatusText");
const chatForm = document.getElementById("chatForm");
const chatInput = document.getElementById("chatInput");
const chatMessages = document.getElementById("chatMessages");
const saveHistoryToggle = document.getElementById("saveHistoryToggle");
const historyList = document.getElementById("historyList");
const emergencyAlertBox = document.getElementById("emergencyAlertBox");
const emergencyTitle = document.getElementById("emergencyTitle");
const emergencySummary = document.getElementById("emergencySummary");
const emergencyReasons = document.getElementById("emergencyReasons");
const emergencyActions = document.getElementById("emergencyActions");

function escapeHtml(str) {
    return String(str)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#39;");
}

function formatSimpleMarkdown(text) {
    let safe = escapeHtml(text);
    safe = safe.replace(/^###\s+(.+)$/gm, "<strong>$1</strong>");
    safe = safe.replace(/^##\s+(.+)$/gm, "<strong>$1</strong>");
    safe = safe.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
    safe = safe.replace(/\*(.+?)\*/g, "<em>$1</em>");
    safe = safe.replace(/`([^`]+)`/g, "<code>$1</code>");
    return safe;
}

function switchTab(tabName) {
    document.querySelectorAll(".nav-btn").forEach((btn) => {
        btn.classList.toggle("active", btn.dataset.tab === tabName);
    });
    document.querySelectorAll(".tab-panel").forEach((panel) => {
        panel.classList.toggle("active", panel.id === `tab-${tabName}`);
    });
}

const CARD_LABELS = {
    en: {
        common_symptoms: "Common Symptoms:",
        solutions: "Safe Care & Lifestyle Solutions:",
        medical_mgmt: "Medical Management:",
        when_care: "When to Seek Care:",
        service: "Service:",
        ask_disease: "Ask AB Healthcare About This",
        ask_chat: "Ask in Chatbot",
        ask_med: "Ask Details in Chat",
        form: "Form:",
        access: "Access:",
        brands: "Brands:",
        precautions: "Safety Precautions (No Dosage Advice):",
        side_effects: "Possible Side Effects:",
        when_visit: "When to Visit:",
        availability: "Availability:",
        helpline: "Helpline / Guidance:",
        welcome: 'Hi! I\'m <strong>AB Healthcare</strong>. Ask me about any symptom (like <em>head pain, fever, acidity</em>), health condition, or tablet — by typing or tapping 🎤.',
        footer_note: "AB Healthcare gives general health info only — consult a doctor for diagnosis or prescriptions. Call 108/112 in emergencies.",
        showing_diseases: (n) => `Showing ${n} health condition(s) & care solutions.`,
        showing_meds: (n) => `Showing ${n} tablet(s) & medicine reference entries.`,
    },
    kn: {
        common_symptoms: "ಸಾಮಾನ್ಯ ಲಕ್ಷಣಗಳು:",
        solutions: "ಸುರಕ್ಷಿತ ಆರೈಕೆ ಮತ್ತು ಜೀವನಶೈಲಿ ಪರಿಹಾರಗಳು:",
        medical_mgmt: "ವೈದ್ಯಕೀಯ ಚಿಕಿತ್ಸಾ ಮಾಹಿತಿ:",
        when_care: "ವೈದ್ಯರನ್ನು ಯಾವಾಗ ಭೇಟಿಯಾಗಬೇಕು:",
        service: "ಆರೋಗ್ಯ ಸೇವೆ:",
        ask_disease: "ಇದರ ಬಗ್ಗೆ ಚಾಟ್‌ನಲ್ಲಿ ಕೇಳಿ",
        ask_chat: "ಚಾಟ್‌ಬಾಟ್‌ನಲ್ಲಿ ಕೇಳಿ",
        ask_med: "ಮಾತ್ರೆಯ ವಿವರ ಕೇಳಿ",
        form: "ರೂಪ:",
        access: "ಲಭ್ಯತೆ:",
        brands: "ಬ್ರಾಂಡ್‌ಗಳು:",
        precautions: "ಸುರಕ್ಷತಾ ಮುನ್ನೆಚ್ಚರಿಕೆಗಳು (ಪ್ರಮಾಣ ಸಲಹೆ ಇಲ್ಲ):",
        side_effects: "ಸಂಭವನೀಯ ಅಡ್ಡಪರಿಣಾಮಗಳು:",
        when_visit: "ಯಾವಾಗ ಭೇಟಿ ನೀಡಬೇಕು:",
        availability: "ಲಭ್ಯತೆಯ ಸಮಯ:",
        helpline: "ಸಹಾಯವಾಣಿ / ಮಾರ್ಗದರ್ಶನ:",
        welcome: 'ನಮಸ್ಕಾರ! ನಾನು <strong>AB Healthcare</strong>. <em>ತಲೆನೋವು, ಜ್ವರ, ಗ್ಯಾಸ್ಟ್ರಿಕ್</em> ಮುಂತಾದ ಯಾವುದೇ ಲಕ್ಷಣ, ರೋಗ ಅಥವಾ ಮಾತ್ರೆಯ ಬಗ್ಗೆ ಟೈಪ್ ಮಾಡಿ ಅಥವಾ 🎤 ಒತ್ತಿ ಕನ್ನಡದಲ್ಲಿ ಕೇಳಿ.',
        footer_note: "AB Healthcare ಸಾಮಾನ್ಯ ಆರೋಗ್ಯ ಮಾಹಿತಿಯನ್ನು ಮಾತ್ರ ನೀಡುತ್ತದೆ — ರೋಗನಿರ್ಣಯ ಅಥವಾ ಚಿಕಿತ್ಸೆಗಾಗಿ ವೈದ್ಯರನ್ನು ಭೇಟಿ ಮಾಡಿ. ತುರ್ತು ಸಂದರ್ಭದಲ್ಲಿ 108/112 ಗೆ ಕರೆ ಮಾಡಿ.",
        showing_diseases: (n) => `${n} ಆರೋಗ್ಯ ಸಮಸ್ಯೆಗಳು ಮತ್ತು ಪರಿಹಾರಗಳನ್ನು ತೋರಿಸಲಾಗುತ್ತಿದೆ.`,
        showing_meds: (n) => `${n} ಮಾತ್ರೆಗಳು ಮತ್ತು ಔಷಧಿ ಮಾಹಿತಿಯನ್ನು ತೋರಿಸಲಾಗುತ್ತಿದೆ.`,
    },
    hi: {
        common_symptoms: "सामान्य लक्षण:",
        solutions: "सुरक्षित देखभाल और जीवनशैली समाधान:",
        medical_mgmt: "चिकित्सीय प्रबंधन:",
        when_care: "डॉक्टर से कब मिलें:",
        service: "स्वास्थ्य सेवा:",
        ask_disease: "चैट में इसके बारे में पूछें",
        ask_chat: "चैटबॉट में पूछें",
        ask_med: "दवा का विवरण पूछें",
        form: "प्रकार:",
        access: "उपलब्धता:",
        brands: "ब्रांड:",
        precautions: "सुरक्षा सावधानियाँ (खुराक सलाह नहीं):",
        side_effects: "संभावित दुष्प्रभाव:",
        when_visit: "कब जाएं:",
        availability: "उपलब्धता समय:",
        helpline: "हेल्पलाइन / मार्गदर्शन:",
        welcome: 'नमस्ते! मैं <strong>AB Healthcare</strong> हूँ। सिर दर्द, बुखार, एसिडिटी जैसे किसी भी लक्षण, रोग या टैबलेट के बारे में लिखकर या 🎤 दबाकर पूछें।',
        footer_note: "AB Healthcare केवल सामान्य स्वास्थ्य जानकारी देता है — निदान या दवा के लिए डॉक्टर से मिलें। आपातकाल में 108/112 पर कॉल करें।",
        showing_diseases: (n) => `${n} स्वास्थ्य स्थितियाँ और देखभाल समाधान दिखाए जा रहे हैं।`,
        showing_meds: (n) => `${n} टैबलेट और दवाइयाँ दिखाई जा रही हैं।`,
    },
};

function applyLanguage(lang) {
    state.language = lang;
    const dict = I18N[lang] || I18N.en;
    const labels = CARD_LABELS[lang] || CARD_LABELS.en;
    disclaimerText.textContent = dict.disclaimer;
    brandSubtitle.textContent = dict.brandSubtitle;
    chatInput.placeholder = dict.placeholder;

    const welcomeEl = document.getElementById("welcomeBubble");
    if (welcomeEl && labels.welcome) {
        welcomeEl.innerHTML = labels.welcome;
        state.lastAssistantReply = welcomeEl.textContent.trim();
    }
    const footerEl = document.getElementById("chatFooterNote");
    if (footerEl && labels.footer_note) {
        footerEl.textContent = labels.footer_note;
    }

    document.querySelectorAll("[data-i18n]").forEach((el) => {
        const key = el.dataset.i18n;
        if (dict[key]) {
            el.textContent = dict[key];
        }
    });
    if (dict.voice_hint && voiceHintText) {
        voiceHintText.textContent = dict.voice_hint;
    }
    if (state.recognition) {
        state.recognition.lang = SPEECH_LOCALES[lang] || "en-IN";
    }

    loadSymptoms();
    loadDiseases();
    loadMedicines();
    loadServices();
}

function stripMarkdownForSpeech(text) {
    return String(text || "")
        .replace(/[#>*_`]/g, " ")
        .replace(/\s+/g, " ")
        .trim();
}

function _cancelSpeechOnly() {
    state.speechQueueId += 1;
    state.isSpeaking = false;
    state.speechCooldownUntil = Date.now() + 700;
    if ("speechSynthesis" in window) {
        try {
            window.speechSynthesis.cancel();
            window.speechSynthesis.resume();
        } catch {
            // ignore
        }
    }
}

function stopSpeaking() {
    _cancelSpeechOnly();
    if ("speechSynthesis" in window) {
        // Second flush ensures Windows Chrome clears any queued/active utterance mid-word
        const queueIdAtStop = state.speechQueueId;
        setTimeout(() => {
            if (state.speechQueueId === queueIdAtStop) {
                try {
                    window.speechSynthesis.cancel();
                } catch {
                    // ignore
                }
            }
        }, 50);
    }
}

function isBotEcho(transcript) {
    if (!state.lastBotSpokenLower) return false;
    const words = String(transcript || "")
        .toLowerCase()
        .split(/\s+/)
        .filter((w) => w.length > 2);
    if (!words.length) return false;
    const overlapCount = words.filter((w) => state.lastBotSpokenLower.includes(w)).length;
    return overlapCount / words.length >= 0.5;
}

function _pickVoiceForLang(lang) {
    const targetLocale = SPEECH_LOCALES[lang] || "en-IN";
    const voices = window.speechSynthesis.getVoices() || [];
    return (
        voices.find((v) => v.lang.toLowerCase() === targetLocale.toLowerCase()) ||
        voices.find((v) => v.lang.toLowerCase().startsWith(lang)) ||
        voices.find((v) => v.default) ||
        null
    );
}

function speakText(text, lang = state.language) {
    if (!("speechSynthesis" in window)) return;
    const wasBusy = window.speechSynthesis.speaking || window.speechSynthesis.pending;
    _cancelSpeechOnly();
    const clean = stripMarkdownForSpeech(text);
    if (!clean) return;

    const myQueueId = state.speechQueueId;
    state.lastBotSpokenLower = clean.toLowerCase();

    // Keep voice output concise (up to 6 sentences) so replies sound natural and responsive
    const rawChunks = clean.match(/[^.!?।]+[.!?।]*/g) || [clean];
    const trimmedChunks = rawChunks.map((c) => c.trim()).filter(Boolean).slice(0, 6);
    const targetLocale = SPEECH_LOCALES[lang] || "en-IN";
    let voice = _pickVoiceForLang(lang);
    let retriedWithoutVoice = false;

    let idx = 0;
    const speakNext = () => {
        if (state.speechQueueId !== myQueueId) return;
        if (idx >= trimmedChunks.length) {
            state.isSpeaking = false;
            state.speechCooldownUntil = Date.now() + 1200;
            return;
        }
        const currentChunk = trimmedChunks[idx];
        const utterance = new SpeechSynthesisUtterance(currentChunk);
        utterance.lang = targetLocale;
        if (voice && !retriedWithoutVoice) {
            utterance.voice = voice;
        }
        utterance.rate = 1.0;
        utterance.volume = 1.0;

        utterance.onstart = () => {
            if (state.speechQueueId === myQueueId) state.isSpeaking = true;
        };
        utterance.onend = () => {
            if (state.speechQueueId === myQueueId) {
                idx += 1;
                retriedWithoutVoice = false;
                // Brief 260ms quiet window between sentences lets the mic catch "stop" cleanly
                setTimeout(() => {
                    if (state.speechQueueId === myQueueId) speakNext();
                }, 260);
            }
        };
        utterance.onerror = () => {
            if (state.speechQueueId === myQueueId && voice && !retriedWithoutVoice) {
                retriedWithoutVoice = true;
                voice = null;
                speakNext();
                return;
            }
            state.isSpeaking = false;
            state.speechCooldownUntil = Date.now() + 800;
        };

        state.isSpeaking = true;
        try {
            window.speechSynthesis.resume();
        } catch {
            // ignore
        }
        window.speechSynthesis.speak(utterance);
    };

    if (wasBusy) {
        setTimeout(speakNext, 40);
    } else {
        speakNext();
    }
}

if ("speechSynthesis" in window) {
    window.speechSynthesis.getVoices();
    window.speechSynthesis.onvoiceschanged = () => {
        window.speechSynthesis.getVoices();
    };
}

function appendMessage(
    role,
    content,
    metaLabel = "",
    isEmergency = false,
    suggestedTablets = [],
    voiceSummary = ""
) {
    const wrapper = document.createElement("div");
    wrapper.className = `message ${role}${isEmergency ? " emergency" : ""}`;

    const meta = document.createElement("div");
    meta.className = "msg-meta";
    meta.textContent = metaLabel || (role === "user" ? "You" : "AB Healthcare");

    if (role === "assistant") {
        state.lastAssistantReply = content;
        state.lastAssistantVoiceText = voiceSummary || content;
        const speakBtn = document.createElement("button");
        speakBtn.type = "button";
        speakBtn.className = "speak-msg-btn";
        speakBtn.textContent = "🔊 Listen";
        speakBtn.addEventListener("click", () => speakText(voiceSummary || content, state.language));
        meta.appendChild(speakBtn);
    }

    const bubble = document.createElement("div");
    bubble.className = "msg-bubble";
    bubble.innerHTML = formatSimpleMarkdown(content);

    if (role === "assistant" && Array.isArray(suggestedTablets) && suggestedTablets.length) {
        const chipRow = document.createElement("div");
        chipRow.className = "inline-tablet-chips";
        suggestedTablets.forEach((tab) => {
            const chip = document.createElement("button");
            chip.type = "button";
            chip.className = "inline-tablet-chip";
            chip.textContent = `💊 ${tab.name}`;
            chip.title = "View full tablet reference & precautions";
            chip.addEventListener("click", () => {
                showSuggestedTablets(tab.name, content, [tab]);
            });
            chipRow.appendChild(chip);
        });
        bubble.appendChild(chipRow);
    }

    wrapper.appendChild(meta);
    wrapper.appendChild(bubble);
    chatMessages.appendChild(wrapper);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function showEmergencyAlert(alertData) {
    emergencyTitle.textContent = alertData.title;
    emergencySummary.textContent = alertData.summary;
    emergencyReasons.textContent =
        alertData.reasons && alertData.reasons.length
            ? `Indicators detected: ${alertData.reasons.join(", ")}`
            : "";
    emergencyActions.innerHTML = "";
    (alertData.actions || []).forEach((step) => {
        const li = document.createElement("li");
        li.textContent = step;
        emergencyActions.appendChild(li);
    });
    emergencyAlertBox.classList.remove("hidden");
    emergencyAlertBox.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

async function sendChatMessage(messageText, fromVoice = false) {
    const trimmed = messageText.trim();
    if (!trimmed) return;

    appendMessage("user", trimmed, fromVoice ? "You (Voice)" : "You");
    chatInput.value = "";

    try {
        const res = await fetch("/api/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                message: trimmed,
                language: state.language,
                save_history: saveHistoryToggle.checked,
                conversation_id: state.conversationId,
                context: {
                    last_topic: state.lastTopic,
                    recent_turns: state.recentTurns.slice(-6),
                },
            }),
        });
        const data = await res.json();
        if (!res.ok) {
            appendMessage("assistant", data.error || "Unable to process request.", "AB Healthcare");
            return;
        }

        if (data.conversation_id) {
            state.conversationId = data.conversation_id;
            loadHistoryList();
        }
        if (data.active_topic) {
            state.lastTopic = data.active_topic;
        }
        state.recentTurns.push({ role: "user", content: trimmed });
        state.recentTurns.push({ role: "assistant", content: data.reply });
        if (state.recentTurns.length > 10) {
            state.recentTurns = state.recentTurns.slice(-10);
        }

        if (data.is_emergency && data.emergency_alert) {
            showEmergencyAlert(data.emergency_alert);
        }
        const voiceText = data.voice_summary || data.reply;
        appendMessage(
            "assistant",
            data.reply,
            data.source || "AB Healthcare",
            Boolean(data.is_emergency),
            data.suggested_tablets || [],
            voiceText
        );

        // Speak whenever Voice Reply is ON (default) or user used mic and hasn't muted
        if (!state.voiceMuted && (fromVoice || (autoSpeakToggle && autoSpeakToggle.checked))) {
            speakText(voiceText, state.language);
        }
    } catch {
        appendMessage("assistant", "Connection error: please ensure the Flask server is running.", "System");
    }
}

async function loadStatus() {
    try {
        const res = await fetch("/api/status");
        const data = await res.json();
        engineStatusText.textContent = `${data.ai_mode} (${data.voice_nlu_intents || 0} intents • ${data.diseases_count || 0} conditions • ${data.medicines_count || 0} tablets)`;
    } catch {
        engineStatusText.textContent = "Server Offline";
    }
}

async function loadDiseases() {
    const q = document.getElementById("diseaseSearch").value.trim();
    const catSelect = document.getElementById("diseaseCategoryFilter");
    const selectedCategory = catSelect.value;

    const res = await fetch(
        `/api/diseases?q=${encodeURIComponent(q)}&category=${encodeURIComponent(selectedCategory)}&language=${state.language}`
    );
    const data = await res.json();

    if (!state.categoriesLoaded && data.categories) {
        data.categories.forEach((cat) => {
            const opt = document.createElement("option");
            opt.value = cat.toLowerCase();
            opt.textContent = cat;
            catSelect.appendChild(opt);
        });
        state.categoriesLoaded = true;
    }

    const L = CARD_LABELS[state.language] || CARD_LABELS.en;
    const countNote = document.getElementById("diseaseCountNote");
    countNote.textContent = L.showing_diseases(data.total);

    const grid = document.getElementById("diseaseGrid");
    grid.innerHTML = "";

    (data.diseases || []).forEach((d) => {
        const card = document.createElement("article");
        card.className = "info-card";
        card.innerHTML = `
            <span class="tag">${escapeHtml(d.category)}</span>
            <h3>${escapeHtml(d.name)}</h3>
            <p>${escapeHtml(d.overview)}</p>
            <strong>${escapeHtml(L.common_symptoms)}</strong>
            <ul>${d.common_symptoms.map((s) => `<li>${escapeHtml(s)}</li>`).join("")}</ul>
            <div class="solution-box">
                <strong>${escapeHtml(L.solutions)}</strong>
                <ul>${d.care_solutions.map((c) => `<li>${escapeHtml(c)}</li>`).join("")}</ul>
            </div>
            <p><strong>${escapeHtml(L.medical_mgmt)}</strong> ${escapeHtml(d.medical_management)}</p>
            <strong>${escapeHtml(L.when_care)}</strong>
            <ul>${d.when_to_seek_care.map((w) => `<li>${escapeHtml(w)}</li>`).join("")}</ul>
            <p class="muted-note"><strong>${escapeHtml(L.service)}</strong> ${escapeHtml(d.recommended_service)}</p>
            <button class="card-action-btn" type="button">${escapeHtml(L.ask_disease)}</button>
        `;
        card.querySelector(".card-action-btn").addEventListener("click", () => {
            switchTab("chat");
            sendChatMessage(d.name);
        });
        grid.appendChild(card);
    });
}

async function loadSymptoms() {
    const L = CARD_LABELS[state.language] || CARD_LABELS.en;
    const q = document.getElementById("symptomSearch").value.trim();
    const res = await fetch(`/api/symptoms?q=${encodeURIComponent(q)}&language=${state.language}`);
    const data = await res.json();
    const grid = document.getElementById("symptomGrid");
    grid.innerHTML = "";

    (data.symptoms || []).forEach((s) => {
        const card = document.createElement("article");
        card.className = "info-card";
        card.innerHTML = `
            <span class="tag">${escapeHtml(s.recommended_service)}</span>
            <h3>${escapeHtml(s.name)}</h3>
            <p>${escapeHtml(s.overview)}</p>
            <strong>${escapeHtml(L.when_care)}</strong>
            <ul>${s.when_to_seek_care.map((w) => `<li>${escapeHtml(w)}</li>`).join("")}</ul>
            <button class="card-action-btn" type="button">${escapeHtml(L.ask_chat)}</button>
        `;
        card.querySelector(".card-action-btn").addEventListener("click", () => {
            switchTab("chat");
            sendChatMessage(s.name);
        });
        grid.appendChild(card);
    });
}

function renderMedicineCards(medicines) {
    const L = CARD_LABELS[state.language] || CARD_LABELS.en;
    const grid = document.getElementById("medicineGrid");
    grid.innerHTML = "";

    (medicines || []).forEach((m) => {
        const card = document.createElement("article");
        card.className = "info-card";
        card.innerHTML = `
            <span class="tag">${escapeHtml(m.category)}</span>
            <h3>${escapeHtml(m.name)}</h3>
            <p class="muted-note"><strong>${escapeHtml(L.form)}</strong> ${escapeHtml(m.dosage_form || "Tablet")} • <strong>${escapeHtml(L.access)}</strong> ${escapeHtml(m.rx_status || "Consult Doctor")}</p>
            <p><strong>${escapeHtml(L.brands)}</strong> ${escapeHtml(m.common_brands.join(", "))}</p>
            <p>${escapeHtml(m.uses)}</p>
            <div class="solution-box">
                <strong>${escapeHtml(L.precautions)}</strong>
                <ul>${m.precautions.map((p) => `<li>${escapeHtml(p)}</li>`).join("")}</ul>
            </div>
            <strong>${escapeHtml(L.side_effects)}</strong>
            <ul>${m.side_effects.map((s) => `<li>${escapeHtml(s)}</li>`).join("")}</ul>
            <p class="muted-note">Ref: ${escapeHtml(m.reference)}</p>
            <button class="card-action-btn" type="button">${escapeHtml(L.ask_med)}</button>
        `;
        card.querySelector(".card-action-btn").addEventListener("click", () => {
            switchTab("chat");
            sendChatMessage(m.name);
        });
        grid.appendChild(card);
    });
}

function showSuggestedTablets(queryText, fullReply, tablets) {
    if (suggestedTabletBanner && suggestedBannerTitle && suggestedBannerSummary) {
        suggestedBannerTitle.textContent = `Tablet References for "${queryText}" (Consult Doctor/Pharmacist — No Personalized Dosage)`;
        const firstLines = stripMarkdownForSpeech(fullReply).slice(0, 260);
        suggestedBannerSummary.textContent = `${firstLines}...`;
        suggestedTabletBanner.classList.remove("hidden");
    }
    const countNote = document.getElementById("medicineCountNote");
    if (countNote) {
        countNote.textContent = `Showing ${tablets.length} suggested tablet/medicine reference(s) for "${queryText}".`;
    }
    renderMedicineCards(tablets);
    switchTab("medicines");
}

async function loadMedicines() {
    if (suggestedTabletBanner) {
        suggestedTabletBanner.classList.add("hidden");
    }
    const q = document.getElementById("medicineSearch").value.trim();
    const catSelect = document.getElementById("medicineCategoryFilter");
    const selectedCategory = catSelect.value;

    const res = await fetch(
        `/api/medicines?q=${encodeURIComponent(q)}&category=${encodeURIComponent(selectedCategory)}&language=${state.language}`
    );
    const data = await res.json();

    if (!state.medCategoriesLoaded && data.categories) {
        data.categories.forEach((cat) => {
            const opt = document.createElement("option");
            opt.value = cat.toLowerCase();
            opt.textContent = cat;
            catSelect.appendChild(opt);
        });
        state.medCategoriesLoaded = true;
    }

    const L = CARD_LABELS[state.language] || CARD_LABELS.en;
    const countNote = document.getElementById("medicineCountNote");
    countNote.textContent = L.showing_meds(data.total ?? (data.medicines || []).length);
    renderMedicineCards(data.medicines || []);
}

async function loadServices() {
    const L = CARD_LABELS[state.language] || CARD_LABELS.en;
    const q = document.getElementById("serviceSearch").value.trim();
    const type = document.getElementById("serviceTypeFilter").value;
    const res = await fetch(
        `/api/services?q=${encodeURIComponent(q)}&type=${encodeURIComponent(type)}&language=${state.language}`
    );
    const data = await res.json();
    const grid = document.getElementById("serviceGrid");
    grid.innerHTML = "";

    (data.services || []).forEach((svc) => {
        const card = document.createElement("article");
        card.className = "info-card";
        card.innerHTML = `
            <span class="tag">${escapeHtml(svc.type)}</span>
            <h3>${escapeHtml(svc.name)}</h3>
            <p><strong>${escapeHtml(L.when_visit)}</strong> ${escapeHtml(svc.when_to_visit)}</p>
            <p><strong>${escapeHtml(L.availability)}</strong> ${escapeHtml(svc.availability)}</p>
            <p><strong>${escapeHtml(L.helpline)}</strong> ${escapeHtml(svc.helpline)}</p>
        `;
        grid.appendChild(card);
    });
}

async function loadHistoryList() {
    const res = await fetch("/api/history");
    const data = await res.json();
    historyList.innerHTML = "";
    const convs = data.conversations || [];

    if (!convs.length) {
        historyList.innerHTML = '<p class="muted-note">No saved chats yet.</p>';
        return;
    }

    convs.forEach((c) => {
        const row = document.createElement("div");
        row.className = "history-item";
        row.innerHTML = `
            <button class="history-load-btn" type="button" title="${escapeHtml(c.title)}">${escapeHtml(c.title)}</button>
            <button class="history-del-btn" type="button" title="Delete">&times;</button>
        `;
        row.querySelector(".history-load-btn").addEventListener("click", () => openConversation(c.id));
        row.querySelector(".history-del-btn").addEventListener("click", () => deleteConversation(c.id));
        historyList.appendChild(row);
    });
}

async function openConversation(convId) {
    const res = await fetch(`/api/history/${encodeURIComponent(convId)}`);
    if (!res.ok) return;
    const data = await res.json();
    state.conversationId = convId;
    chatMessages.innerHTML = "";
    (data.messages || []).forEach((m) => {
        appendMessage(
            m.role,
            m.content,
            m.role === "user" ? "You" : "AB Healthcare (Saved)",
            Boolean(m.is_emergency)
        );
    });
    switchTab("chat");
}

async function deleteConversation(convId) {
    await fetch(`/api/history/${encodeURIComponent(convId)}`, { method: "DELETE" });
    if (state.conversationId === convId) {
        state.conversationId = null;
    }
    loadHistoryList();
}

document.querySelectorAll(".nav-btn").forEach((btn) => {
    btn.addEventListener("click", () => switchTab(btn.dataset.tab));
});

document.querySelectorAll(".dash-card").forEach((card) => {
    card.addEventListener("click", () => {
        if (card.dataset.jump) {
            switchTab(card.dataset.jump);
        } else if (card.dataset.prompt) {
            switchTab("chat");
            sendChatMessage(card.dataset.prompt);
        }
    });
});

languageSelect.addEventListener("change", (e) => applyLanguage(e.target.value));

chatForm.addEventListener("submit", (e) => {
    e.preventDefault();
    sendChatMessage(chatInput.value);
});

document.getElementById("newChatBtn").addEventListener("click", () => {
    state.conversationId = null;
    state.lastTopic = null;
    state.recentTurns = [];
    chatMessages.innerHTML = "";
    appendMessage(
        "assistant",
        "Started a new consultation session. How can AB Healthcare help you today?",
        "AB Healthcare"
    );
});

document.getElementById("clearHistoryBtn").addEventListener("click", async () => {
    await fetch("/api/history", { method: "DELETE" });
    state.conversationId = null;
    loadHistoryList();
});

document.getElementById("closeEmergencyBtn").addEventListener("click", () => {
    emergencyAlertBox.classList.add("hidden");
});

document.getElementById("emergencyQuickBtn").addEventListener("click", () => {
    showEmergencyAlert({
        title: "Emergency Helplines & Urgent Care",
        summary:
            "If you or someone nearby has chest pain, trouble breathing, stroke signs, severe bleeding, or loss of consciousness, seek urgent medical care immediately.",
        reasons: ["Direct Emergency Reference"],
        actions: [
            "India: Call 108 (Ambulance) or 112 (National Emergency).",
            "Mental Health Support (India): Call 14416 (Tele-MANAS).",
            "US / International: Call 911 or your local emergency number.",
        ],
    });
});

document.getElementById("diseaseSearch").addEventListener("input", loadDiseases);
document.getElementById("diseaseCategoryFilter").addEventListener("change", loadDiseases);
document.getElementById("symptomSearch").addEventListener("input", loadSymptoms);
document.getElementById("medicineSearch").addEventListener("input", loadMedicines);
document.getElementById("medicineCategoryFilter").addEventListener("change", loadMedicines);
document.getElementById("serviceSearch").addEventListener("input", loadServices);
document.getElementById("serviceTypeFilter").addEventListener("change", loadServices);

const reportFileInput = document.getElementById("reportFileInput");
const selectedFileName = document.getElementById("selectedFileName");
const reportTextInput = document.getElementById("reportTextInput");
const reportResults = document.getElementById("reportResults");

reportFileInput.addEventListener("change", () => {
    const file = reportFileInput.files[0];
    selectedFileName.textContent = file
        ? `Selected: ${file.name}`
        : "Select a PDF medical report (.pdf)";
});

document.getElementById("loadSampleReportBtn").addEventListener("click", () => {
    reportTextInput.value =
        "Complete Blood Count & Metabolic Panel\n" +
        "Hemoglobin: 11.2 g/dL\n" +
        "WBC: 7800 /uL\n" +
        "Platelets: 240000 /uL\n" +
        "Fasting Glucose: 108 mg/dL\n" +
        "HbA1c: 6.1 %\n" +
        "Total Cholesterol: 215 mg/dL\n" +
        "HDL Cholesterol: 48 mg/dL\n" +
        "TSH: 3.1 mIU/L\n" +
        "Vitamin D: 18 ng/mL";
});

document.getElementById("reportForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const formData = new FormData();
    if (reportFileInput.files[0]) {
        formData.append("report_file", reportFileInput.files[0]);
    }
    formData.append("report_text", reportTextInput.value);
    formData.append("language", state.language);
    formData.append(
        "allow_ai_summary",
        document.getElementById("allowAiReportSummary").checked ? "true" : "false"
    );

    reportResults.innerHTML = "<p class='muted-note'>Extracting and analyzing report markers...</p>";

    try {
        const res = await fetch("/api/analyze-report", {
            method: "POST",
            body: formData,
        });
        const data = await res.json();
        if (!res.ok) {
            reportResults.innerHTML = `<p style="color:#b91c1c;"><strong>Error:</strong> ${escapeHtml(data.error || "Analysis failed.")}</p>`;
            return;
        }

        const findingsHtml = (data.findings || [])
            .map((f) => {
                const badgeClass = f.status === "Typical Range" ? "normal" : "abnormal";
                return `
                    <div class="finding-item">
                        <div class="finding-header">
                            <strong>${escapeHtml(f.name)}: ${escapeHtml(f.value)} ${escapeHtml(f.unit)}</strong>
                            <span class="status-badge ${badgeClass}">${escapeHtml(f.status)}</span>
                        </div>
                        <p class="muted-note"><strong>Typical Reference:</strong> ${escapeHtml(f.reference_range)}</p>
                        <p>${escapeHtml(f.meaning)} ${escapeHtml(f.explanation)}</p>
                    </div>
                `;
            })
            .join("");

        reportResults.innerHTML = `
            <h3>Report Explanation (${escapeHtml(data.source_file)})</h3>
            <p>${escapeHtml(data.summary)}</p>
            <div>${findingsHtml || '<p class="muted-note">No standard numeric markers matched automatically.</p>'}</div>
            <p class="muted-note"><em>${escapeHtml(data.disclaimer)}</em></p>
        `;
    } catch {
        reportResults.innerHTML = '<p style="color:#b91c1c;">Connection error while analyzing report.</p>';
    }
});

// ---------------------------------------------------------------------------
// Continuous Multilingual Voice Commands & Speech Recognition (EN / KN / HI)
// ---------------------------------------------------------------------------

function setVoiceUiListening(listening, labelText = "") {
    state.isListening = listening;
    if (micBtn) micBtn.classList.toggle("listening", listening);
    if (sidebarMicBtn) sidebarMicBtn.classList.toggle("listening", listening);
    if (voiceStatusBar) voiceStatusBar.classList.toggle("hidden", !listening);
    if (voiceStatusText && labelText) voiceStatusText.textContent = labelText;
}

function isMuteOnlyCommand(rawText) {
    const lower = (rawText || "").trim().toLowerCase();
    if (!lower) return false;
    const mutePhrases = [
        "stop speaking",
        "stop talking",
        "don't speak",
        "do not speak",
        "be quiet",
        "quiet",
        "mute",
        "shut up",
        "चुप",
        "आवाज़ बंद",
        "बोलना बंद",
        "ಮಾತನಾಡಬೇಡ",
    ];
    return mutePhrases.some((w) => lower.includes(w));
}

function isStopCommand(rawText) {
    const lower = (rawText || "").trim().toLowerCase();
    if (!lower) return false;
    if (/\b(stop|cancel|quit|halt|silence)\b/.test(lower)) return true;
    // While actively speaking, catch common STT mishearings of "stop" ("top", "to top", "pause", "enough")
    if (state.isSpeaking && /\b(top|to top|stomp|stock|pause|enough|shut)\b/.test(lower)) {
        return true;
    }
    const stopWords = [
        "स्टॉप",
        "बंद करो",
        "बंद",
        "रुक जाओ",
        "रुको",
        "बस",
        "ಸ್ಟಾಪ್",
        "ನಿಲ್ಲಿಸು",
        "ನಿಲ್ಲಿಸಿ",
        "ಬಂದ್",
        "ಸಾಕು",
        "ಬೇಡ",
    ];
    return stopWords.some((w) => lower.includes(w));
}

function stopVoiceListening(showNote = false) {
    state.manualStop = true;
    state.continuousVoiceActive = false;
    if (autoSpeakToggle) autoSpeakToggle.checked = false;
    stopSpeaking();
    if (state.recognition) {
        try {
            state.recognition.abort();
        } catch {
            try {
                state.recognition.stop();
            } catch {
                // ignore
            }
        }
        state.recognition = null;
    }
    setVoiceUiListening(false);
    if (showNote) {
        appendMessage("assistant", "Stopped speaking and voice listening.", "Voice Assistant");
    }
}

function handleVoiceCommand(rawTranscript, fromVoice = true) {
    const text = (rawTranscript || "").trim();
    const lower = text.toLowerCase();
    if (!text) return;

    // 1. Immediate Mute-Only vs Full Stop
    if (isMuteOnlyCommand(text)) {
        state.voiceMuted = true;
        if (autoSpeakToggle) autoSpeakToggle.checked = false;
        stopSpeaking();
        appendMessage("assistant", "Voice output muted. Say 'speak' anytime if you want me to read aloud.", "Voice Command");
        return;
    }
    if (isStopCommand(text)) {
        state.voiceMuted = true;
        stopVoiceListening(true);
        return;
    }

    // 2. Explicit "Speak" / "Read Aloud" commands
    const autoSpeakOnPhrases = ["auto speak on", "always speak", "voice on", "keep speaking", "हमेशा बोलो", "ಯಾವಾಗಲೂ ಓದು"];
    if (autoSpeakOnPhrases.some((p) => lower.includes(p))) {
        state.voiceMuted = false;
        if (autoSpeakToggle) autoSpeakToggle.checked = true;
        const msg = "Voice reply is now on. I will answer aloud until you say stop or mute.";
        appendMessage("assistant", msg, "Voice Command");
        speakText(msg, state.language);
        return;
    }

    const speakOncePhrases = [
        "speak",
        "speak it",
        "read",
        "read it",
        "read aloud",
        "say it",
        "tell me aloud",
        "talk to me",
        "बोलो",
        "पढ़ो",
        "सुनाओ",
        "ಓದು",
        "ಓದಿ ಹೇಳು",
        "ಮಾತನಾಡು",
    ];
    if (speakOncePhrases.some((p) => lower === p || lower.startsWith(`${p} `) || lower.endsWith(` ${p}`))) {
        state.voiceMuted = false;
        if (autoSpeakToggle) autoSpeakToggle.checked = true;
        const toRead =
            state.lastAssistantVoiceText ||
            state.lastAssistantReply ||
            "Hi, I am AB Healthcare. Ask me a health question and I will answer you.";
        speakText(toRead, state.language);
        return;
    }

    // 3. Language switch commands (silent unless autoSpeakToggle is checked)
    if (lower.includes("kannada") || lower.includes("ಕನ್ನಡ")) {
        languageSelect.value = "kn";
        applyLanguage("kn");
        const msg = "ಭಾಷೆಯನ್ನು ಕನ್ನಡಕ್ಕೆ ಬದಲಾಯಿಸಲಾಗಿದೆ.";
        appendMessage("assistant", msg, "Voice Command");
        if (autoSpeakToggle.checked) speakText(msg, "kn");
        return;
    }
    if (lower.includes("hindi") || lower.includes("हिंदी") || lower.includes("हिन्दी")) {
        languageSelect.value = "hi";
        applyLanguage("hi");
        const msg = "भाषा हिन्दी में बदल दी गई है।";
        appendMessage("assistant", msg, "Voice Command");
        if (autoSpeakToggle.checked) speakText(msg, "hi");
        return;
    }
    if (lower.includes("switch to english") || lower === "english" || lower.includes("speak in english") || lower.includes("ಇಂಗ್ಲಿಷ್") || lower.includes("अंग्रेजी")) {
        languageSelect.value = "en";
        applyLanguage("en");
        const msg = "Switched language to English.";
        appendMessage("assistant", msg, "Voice Command");
        if (autoSpeakToggle.checked) speakText(msg, "en");
        return;
    }

    // 4. Emergency, History, & Chat Controls
    if (lower === "emergency" || lower === "emergency help" || lower.includes("आपातकाल") || lower.includes("ತುರ್ತು")) {
        document.getElementById("emergencyQuickBtn").click();
        return;
    }
    if (lower.includes("new chat") || lower.includes("clear chat") || lower.includes("नया चैट") || lower.includes("ಹೊಸ ಚಾಟ್")) {
        document.getElementById("newChatBtn").click();
        return;
    }
    if (lower.includes("delete history") || lower.includes("clear history")) {
        document.getElementById("clearHistoryBtn").click();
        appendMessage("assistant", "Saved chat history cleared.", "Voice Command");
        return;
    }
    if (lower.includes("save history on")) {
        saveHistoryToggle.checked = true;
        appendMessage("assistant", "Chat history saving enabled.", "Voice Command");
        return;
    }
    if (lower.includes("save history off")) {
        saveHistoryToggle.checked = false;
        appendMessage("assistant", "Chat history saving disabled.", "Voice Command");
        return;
    }

    // 5. Search / Filter commands (e.g., "search diabetes", "find paracetamol")
    const searchMatch = text.match(/^(?:search|find|lookup|look up)\s+(.+)$/i);
    if (searchMatch && !lower.includes("hospital") && !lower.includes("clinic") && !lower.includes("pharmacy")) {
        const term = searchMatch[1].trim();
        sendChatMessage(term, fromVoice);
        return;
    }

    // 6. Tab navigation voice commands (EN / HI / KN)
    const navTriggers = [
        { tab: "diseases", words: ["open diseases", "show diseases", "go to diseases", "diseases", "रोग दिखाओ", "बीमारी", "ರೋಗಗಳು"] },
        { tab: "medicines", words: ["open medicines", "show medicines", "show tablets", "open tablets", "take me to tablets", "tablets", "दवा दिखाओ", "दवाई", "गोली", "ಔಷಧಿ", "ಮಾತ್ರೆ"] },
        { tab: "symptoms", words: ["open symptoms", "show symptoms", "लक्षण दिखाओ", "ಲಕ್ಷಣಗಳು", "ರೋಗಲಕ್ಷಣ"] },
        { tab: "reports", words: ["open report", "show report", "upload report", "analyze report", "रिपोर्ट दिखाओ", "ವರದಿ"] },
        { tab: "services", words: ["open services", "show services", "find hospital", "find clinic", "find pharmacy", "service finder", "अस्पताल दिखाओ", "ಆಸ್ಪತ್ರೆ"] },
        { tab: "chat", words: ["open chat", "back to chat", "go home", "home", "चैट दिखाओ", "ಮುಖಪುಟ"] },
    ];

    for (const rule of navTriggers) {
        if (rule.words.some((w) => lower === w || lower.includes(w))) {
            switchTab(rule.tab);
            return;
        }
    }

    // 7. Otherwise treat as spoken health question in chat
    switchTab("chat");
    sendChatMessage(text, fromVoice);
}

function startContinuousRecognition() {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SpeechRecognition) {
        appendMessage(
            "assistant",
            "Voice recognition is not supported in this browser. Please open AB Healthcare in Google Chrome or Microsoft Edge.",
            "Voice Assistant"
        );
        return;
    }

    const recognition = new SpeechRecognition();
    state.recognition = recognition;
    recognition.lang = SPEECH_LOCALES[state.language] || "en-IN";
    recognition.continuous = true;
    recognition.interimResults = true;
    recognition.maxAlternatives = 1;

    const langNames = { en: "English (en-IN)", kn: "ಕನ್ನಡ (kn-IN)", hi: "हिन्दी (hi-IN)" };
    setVoiceUiListening(
        true,
        `Continuous listening (${langNames[state.language] || "English"})... Say "stop" anytime to stop.`
    );

    recognition.onresult = (event) => {
        if (state.manualStop) return;
        let interim = "";

        for (let i = event.resultIndex; i < event.results.length; i += 1) {
            const alt = event.results[i][0];
            const transcript = (alt.transcript || "").trim();
            const confidence = typeof alt.confidence === "number" ? alt.confidence : 1;
            if (!transcript || transcript.length < 2) continue;

            // Instant STOP / MUTE detection even during TTS or interim speech
            if (isMuteOnlyCommand(transcript)) {
                if (autoSpeakToggle) autoSpeakToggle.checked = false;
                stopSpeaking();
                return;
            }
            if (isStopCommand(transcript)) {
                stopVoiceListening(true);
                return;
            }

            const inSpeechEchoWindow =
                state.isSpeaking || Date.now() < state.speechCooldownUntil;

            if (event.results[i].isFinal) {
                if (inSpeechEchoWindow || isBotEcho(transcript)) {
                    continue;
                }
                if (confidence > 0 && confidence < 0.42) {
                    continue;
                }
                chatInput.value = "";
                handleVoiceCommand(transcript, true);
            } else if (!inSpeechEchoWindow) {
                interim = transcript;
            }
        }

        if (interim && !state.isSpeaking && Date.now() >= state.speechCooldownUntil) {
            chatInput.value = interim;
        }
    };

    recognition.onerror = (event) => {
        if (state.manualStop) return;
        if (event.error === "no-speech" || event.error === "aborted") {
            return;
        }
        stopVoiceListening(false);
        appendMessage(
            "assistant",
            `Voice input error (${event.error}). Please allow microphone access and try again.`,
            "Voice Assistant"
        );
    };

    recognition.onend = () => {
        if (state.continuousVoiceActive && !state.manualStop) {
            // Keep continuous mode alive seamlessly until user says "stop" or clicks Stop
            setTimeout(() => {
                if (state.continuousVoiceActive && !state.manualStop) {
                    startContinuousRecognition();
                }
            }, 150);
        } else {
            setVoiceUiListening(false);
        }
    };

    try {
        recognition.start();
    } catch {
        // ignore double-start race
    }
}

function toggleVoiceListening() {
    if (state.isListening || state.continuousVoiceActive) {
        stopVoiceListening(true);
        return;
    }
    state.manualStop = false;
    state.voiceMuted = false;
    if (autoSpeakToggle) autoSpeakToggle.checked = true;
    state.continuousVoiceActive = true;
    // Unlock browser TTS audio engine inside the user's mic click gesture
    if ("speechSynthesis" in window) {
        try {
            window.speechSynthesis.resume();
        } catch {
            // ignore
        }
    }
    startContinuousRecognition();
}

if (autoSpeakToggle) {
    autoSpeakToggle.addEventListener("change", () => {
        state.voiceMuted = !autoSpeakToggle.checked;
        if (!autoSpeakToggle.checked) stopSpeaking();
    });
}
document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && (state.isSpeaking || state.isListening || state.continuousVoiceActive)) {
        stopVoiceListening(true);
    }
});

if (micBtn) micBtn.addEventListener("click", toggleVoiceListening);
if (sidebarMicBtn) sidebarMicBtn.addEventListener("click", toggleVoiceListening);
if (stopListeningBtn) stopListeningBtn.addEventListener("click", () => stopVoiceListening(true));
if (stopSpeakBtn) {
    stopSpeakBtn.addEventListener("click", () => {
        if (autoSpeakToggle) autoSpeakToggle.checked = false;
        stopSpeaking();
    });
}

const backToChatBtn = document.getElementById("backToChatBtn");
if (backToChatBtn) backToChatBtn.addEventListener("click", () => switchTab("chat"));
const resetTabletsBtn = document.getElementById("resetTabletsBtn");
if (resetTabletsBtn) {
    resetTabletsBtn.addEventListener("click", () => {
        document.getElementById("medicineSearch").value = "";
        document.getElementById("medicineCategoryFilter").value = "all";
        loadMedicines();
    });
}

loadStatus();
loadDiseases();
loadSymptoms();
loadMedicines();
loadServices();
loadHistoryList();
