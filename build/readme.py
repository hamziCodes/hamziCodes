from pathlib import Path
from urllib.parse import quote

def img(name, href, alt, width="100%"):
    return f'<a href="{href}"><img src="assets/{name}.webp" width="{width}" alt="{alt}"></a>'

def grid(items):
    return "\n".join(
        '<p align="center">\n  ' + "\n  ".join(img(*i, width="49%") for i in items[n:n+2]) + "\n</p>"
        for n in range(0, len(items), 2))

def sec(name, alt):
    return f'<img src="assets/{name}.webp" width="100%" alt="{alt}">'

def badge(label, color="16130f", logo="", logo_color="ffc531"):
    url = f"https://img.shields.io/badge/{quote(label.replace('-', '--'), safe='')}-{color}?style=for-the-badge"
    if logo:
        url += f"&logo={logo}&logoColor={logo_color}"
    return url

def tags(items):
    return "<p>\n" + "\n".join(f'<img src="{badge(n, "132042", l)}" alt="{n}">' for n, l in items) + "\n</p>"

GH = "https://github.com/hamziCodes/"
links = [("hamzicodes.me", "https://hamzicodes.me", "2b5cff", "googlechrome"),
         ("CiNQ Studios", "https://cinqstudios.com", "132042", ""),
         ("LinkedIn", "https://www.linkedin.com/in/hamzasultan-dev/", "0A66C2", ""),
         ("Email", "mailto:contact@hamzicodes.me", "b83a2a", "maildotru")]
link_row = "\n".join(f'<a href="{h}"><img src="{badge(n, c, l, "white")}" alt="{n}"></a>' for n, h, c, l in links)

text = f'''<a href="https://hamzicodes.me"><img src="assets/header.webp" width="100%" alt="Syed M. Hamza Sultan (Hamzi): voice AI developer, CEO of CiNQ Studios, founder of Wavia, Islamabad"></a>

<p align="center">
{link_row}
</p>

## Hi, I'm Hamzi

I'm a final-year BSCS student (Data Science & ML) at Bahria University in Islamabad, and CEO of [CiNQ Studios](https://cinqstudios.com), one of five equal co-founders. I work on voice AI, NLP and full-stack products.

My workflow is deliberate: **research → strategy → AI-assisted build → test → ship.** I use AI tools heavily and I check what they produce.

- **Building:** [Wavia](https://wavia.hamzicodes.me), a real-time voice AI engine, and [Awaaz Khata](https://awaazkhata.hamzicodes.me), my final year project
- **Running:** CiNQ Studios: product, outreach, demos and onboarding
- **Consulting:** Fellow Consultant at Dev Solve, Bahria's student consultation firm
- **Before:** Full Stack AI Developer intern at Finova Solutions (National Incubation Center), summer 2026

{sec("sec-projects", "My own projects")}

{img("wavia", "https://wavia.hamzicodes.me", "Wavia: real-time voice AI agents that answer calls in English, Urdu, Arabic and Malay")}

{grid([
    ("awaaz", "https://awaazkhata.hamzicodes.me", "Awaaz Khata: voice and bill-photo ledger for kiryana shops, final year project with Sameer Hassan, in development"),
    ("suno", "https://suno.wavia.hamzicodes.me", "SUNO: voice typing for Urdu and code-switched speech, a Wavia project, in development"),
    ("phaselock", "https://phaselock.hamzicodes.me", "PhaseLock: phase-gated planning for AI coding agents"),
    ("ctxbank", "https://ctxbank.hamzicodes.me", "CTXbank: local-first memory bank CLI for AI coding agents, written in Go"),
])}

<p align="center">Source: <a href="{GH}PhaseLock">PhaseLock</a> · <a href="{GH}CTXbank">CTXbank</a></p>

{sec("sec-cinq", "CiNQ products I built")}

{grid([
    ("inbox", "https://inbox.cinqstudios.com", "CiNQ Inbox: WhatsApp and Instagram replies from the shop's own catalog"),
    ("phonekhata", "https://phonekhata.cinqstudios.com", "CiNQ PhoneKhata: counter POS for mobile phone shops"),
    ("tapvee", "https://tapvee.cinqstudios.com", "CiNQ Tapvee: NFC and QR table hub for cafes"),
    ("rms", "https://rms.cinqstudios.com", "CiNQ RestaurantOS: restaurant POS and customer app, built with a partner"),
])}

<p align="center">Demos: <a href="https://inbox.cinqstudios.com/demo/">Inbox</a> · <a href="https://phonekhata.cinqstudios.com/demo/">PhoneKhata</a> · <a href="https://tapvee.cinqstudios.com/demo/">Tapvee</a></p>

{sec("sec-uni", "Best of university")}

{grid([
    ("uni-ids", GH + "IDS_PROJECT-SRS_CLASSIFICATION", "Requirements classifier: TF-IDF and Logistic Regression with FastAPI and Flutter, team of two"),
    ("uni-zipify", GH + "Huffman-Compression-QT_Project", "ZIPIFY: Huffman-coding compression app in C++ and Qt, team of three"),
    ("uni-plate", GH + "Plate-Fork-QT_Project", "Plate and Fork: recipe and stock manager in C++ and Qt, team of two"),
    ("uni-flappy", GH + "Flappy-Bird-SFML_Project", "Flappy Bird clone in C++ and SFML, team of three"),
])}

{sec("sec-stack", "The stack")}

**Languages**

{tags([("Python","python"),("TypeScript","typescript"),("JavaScript","javascript"),("Go","go"),("C++","cplusplus"),("Java","openjdk"),("SQL","postgresql"),("Dart","dart")])}

**AI and voice**

{tags([("LLMs",""),("RAG",""),("NLP",""),("VAD",""),("Streaming STT",""),("Neural TTS",""),("WebSockets",""),("Prompt engineering","")])}

**Build and ship**

{tags([("FastAPI","fastapi"),("Node.js","nodedotjs"),("Flutter","flutter"),("React","react"),("Tailwind CSS","tailwindcss"),("PostgreSQL","postgresql"),("Supabase","supabase"),("Firebase","firebase"),("Docker","docker"),("Vercel","vercel"),("n8n","n8n")])}

---

<p align="center">Say hello: <a href="mailto:contact@hamzicodes.me">contact@hamzicodes.me</a></p>
'''
Path(__file__).resolve().parent.parent.joinpath("README.md").write_text(text, encoding="utf-8", newline="\n")
