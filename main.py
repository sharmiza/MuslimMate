

import os
import re

from flask import Flask, jsonify, render_template, request

# Your HTML lives in "MuslimMate Bot/templates/", not next to this file,
# so tell Flask where to find it (path is relative to main.py).
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_DIR = os.path.join(BASE_DIR, "MuslimMate Bot", "templates")
app = Flask(__name__, template_folder=TEMPLATE_DIR)


# --------------------------------------------------------------------------
# Language detection (same idea as the frontend: Malay keywords -> "ms")
# --------------------------------------------------------------------------
MALAY_WORDS = re.compile(
    r"\b(saya|aku|nak|boleh|tolong|apa|mana|bila|berapa|untuk|yang|dan|"
    r"cuaca|makan|makanan|masjid|surau|solat|hari|rancang|perjalanan|"
    r"terima kasih|sila|dekat|tak|tidak|waktu|halo|salam)\b",
    re.IGNORECASE,
)


def detect_lang(text: str) -> str:
    return "ms" if MALAY_WORDS.search(text) else "en"


# --------------------------------------------------------------------------
# Mock replies: (keyword regex, {"en": ..., "ms": ...})
# The first rule that matches wins. Replies are Markdown, which the
# frontend renders (bold, lists, headings, blockquotes).
# --------------------------------------------------------------------------
RULES = [
    (
        r"\b(visa|passport|pasport|immigration)\b",
        {
            "en": "🛂 **Visa tips**\n- Check your destination's rules on the official government site.\n- Make sure your passport is valid for at least 6 months.\n- Apply early, especially for Umrah or Schengen visas.",
            "ms": "🛂 **Tip visa**\n- Semak peraturan di laman web rasmi kerajaan negara tujuan.\n- Pastikan pasport sah sekurang-kurangnya 6 bulan.\n- Mohon awal, terutamanya visa Umrah atau Schengen.",
        },
    ),
    (
        r"\b(pack|packing|bawa|bawaan|luggage|bagasi)\b",
        {
            "en": "🧳 **Packing checklist**\n- Foldable prayer mat and a qibla compass app\n- Modest, breathable clothing\n- Small bottle for wudu\n- Halal snacks for long journeys",
            "ms": "🧳 **Senarai bawaan**\n- Sejadah lipat dan aplikasi kompas kiblat\n- Pakaian sopan dan selesa\n- Botol kecil untuk wuduk\n- Snek halal untuk perjalanan jauh",
        },
    ),
    (
        r"\b(hotel|stay|penginapan|accommodation|homestay)\b",
        {
            "en": "🏨 **Muslim-friendly stays**\nLook for hotels near a mosque that offer prayer mats, a qibla marker and halal breakfast. Message the hotel before booking to confirm.",
            "ms": "🏨 **Penginapan mesra Muslim**\nCari hotel berhampiran masjid yang menyediakan sejadah, tanda kiblat dan sarapan halal. Hubungi hotel sebelum menempah untuk pengesahan.",
        },
    ),
    (
        r"\b(umrah|hajj|haji)\b",
        {
            "en": "🕋 **Umrah & Hajj**\nBook permits and slots only through the official Nusuk app, and travel with a licensed agent. Ask me about Makkah for a sample itinerary.",
            "ms": "🕋 **Umrah & Haji**\nTempah permit dan slot melalui aplikasi rasmi Nusuk sahaja, dan gunakan agensi berlesen. Tanya saya tentang Makkah untuk contoh itinerari.",
        },
    ),
    (
        r"\b(joke|funny|lawak)\b",
        {
            "en": "😄 Why did the traveller bring a prayer mat to the airport? Because delays are a great time for Dhuhr!",
            "ms": "😄 Kenapa pengembara bawa sejadah ke lapangan terbang? Sebab kelewatan penerbangan masa terbaik untuk solat Zohor!",
        },
    ),
    (
        r"\b(who are you|siapa kamu|siapa awak|your name|nama kamu)\b",
        {
            "en": "I'm **MuslimMate**, your halal-friendly travel companion. (Right now I'm a local test version with no AI model attached.)",
            "ms": "Saya **MuslimMate**, pembantu pelancongan mesra halal anda. (Buat masa ini saya versi ujian tempatan tanpa model AI.)",
        },
    ),
]

FALLBACK = {
    "en": "🧪 **Mock backend reply.** I received: “{msg}”.\n\nA real AI model isn't connected yet, so I can only answer a few topics: visas, packing, hotels, Umrah and Hajj.",
    "ms": "🧪 **Balasan backend ujian.** Saya terima: “{msg}”.\n\nModel AI sebenar belum disambungkan, jadi saya hanya boleh jawab beberapa topik: visa, bawaan, hotel, Umrah dan Haji.",
}


def build_reply(message: str, history: list) -> str:
    """Return a Markdown reply for the user's message."""
    lang = detect_lang(message)

    # TODO: Replace with actual LLM API call later
    # `history` is a list of {"role": "user" | "bot", "text": "..."}.
    # Convert it to your provider's message format, call the API here,
    # and return the model's text. Keep the API key in an environment
    # variable (e.g. read from app.env), never in the HTML file.
    for pattern, replies in RULES:
        if re.search(pattern, message, re.IGNORECASE):
            return replies[lang]

    return FALLBACK[lang].format(msg=message[:200])


# --------------------------------------------------------------------------
# Routes
# --------------------------------------------------------------------------
@app.route("/")
def index():
    """Serve the chatbot page."""
    return render_template("muslimmate.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    """
    Request JSON:  {"message": "text", "history": [{"role": "user", "text": "..."}]}
    Response JSON: {"reply": "markdown text"}
    """
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()
    history = data.get("history") or []

    if not message:
        return jsonify({"error": "Field 'message' is required."}), 400

    return jsonify({"reply": build_reply(message, history)})


@app.route("/api/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
