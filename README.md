# MuslimMate

MuslimMate is a halal-friendly travel companion for Muslim travellers. It helps you plan a trip around prayer times, find halal food and mosques, check the weather, and test your knowledge with a short travel quiz.

The app speaks **English** and **Bahasa Melayu**. It detects the language of your message and replies in the same language.

## What you can do

- **Chat** with a travel agent about itineraries, halal food, mosques, prayer times, and weather.
- **Plan a 1- to 3-day itinerary** that includes prayer breaks (Fajr, Zuhr, Asr, Maghrib, and Isha).
- **Look up a city** in the sidebar for suggested halal places, a major mosque, and today’s prayer times.
- **Check the weather** and get packing and prayer tips based on the temperature and conditions.
- **Play the Travel Quiz** on Islamic heritage and halal travel etiquette. Correct answers earn points and unlock ranks (Novice Traveler, Halal Explorer, Global Musafir). Progress is saved in the browser.

Built-in city guides cover Tokyo, Istanbul, Seoul, London, Makkah, Kuala Lumpur, Dubai, and Paris. Other cities get a general guide. Halal suggestions are starting points — always confirm certification when you arrive. Prayer times come from the free [Aladhan](https://aladhan.com/) API when the browser can reach it, and fall back to sample times if it cannot.

## How it is built

| Piece | Role |
| --- | --- |
| `MuslimMate Bot/templates/muslimmate.html` | The whole interface: chat, city guide, quiz, and points. It runs in the browser. |
| `main.py` | A small [Flask](https://flask.palletsprojects.com/) server. It serves the page and exposes `/api/chat` and `/api/health`. |
| `.gitignore` | Keeps the virtual environment, editor files, and secret env files out of Git. |

The chat you see in the browser is handled by the page itself. `main.py` also has a local mock chat endpoint so a real language model can be connected later without putting an API key in the HTML file.

## Run it locally

You need Python 3.

```bash
pip install flask
python main.py
```

Then open [http://127.0.0.1:5000](http://127.0.0.1:5000).

## Optional live data

The app works with no API keys. You can turn on live services later:

- **Prayer times** — already on, via Aladhan. No key is required. The calculation method is set in `CONFIG` inside the HTML file (default: Muslim World League).
- **Weather** — add an [OpenWeatherMap](https://openweathermap.org/api) key in `CONFIG` if you want live weather instead of the sample data.
- **Open answers** — set `LLM_PROVIDER` to `gemini` or `openai` and add that provider’s key if you want a model to answer questions the built-in agent does not recognise.

Keys placed in the HTML file are visible to anyone who opens the page source. For anything beyond a personal demo, call your own backend and keep the key in an environment file such as `app.env`. That file is listed in `.gitignore` and should not be committed.

## Project layout

```
MuslimMate/
├── main.py
├── MuslimMate Bot/
│   └── templates/
│       └── muslimmate.html
├── .gitignore
└── README.md
```
