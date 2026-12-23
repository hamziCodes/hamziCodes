"""Regenerate the README header and cards: python build/build.py (needs Chrome and Pillow)."""
import html
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
SRC = HERE / "src"
OUT = HERE.parent / "assets"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

BASE = """<!doctype html><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,900;1,9..144,900&family=Space+Grotesk:wght@400;500;700&family=Space+Mono:wght@400;700&display=block" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:%(w)spx;height:%(h)spx;overflow:hidden;font-family:'Space Grotesk',sans-serif;color:#16130f;background:transparent}
h1,h2{font-family:Fraunces,serif;font-weight:900;line-height:1}
em{font-style:italic;color:#d94f3d}
.mono{font-family:'Space Mono',monospace;font-weight:700;text-transform:uppercase;letter-spacing:.12em}
.box{position:absolute;inset:0 8px 8px 0;background:#f6f1e7;border:2.5px solid #16130f;border-radius:22px;box-shadow:7px 7px 0 %(shadow)s;overflow:hidden}
.chips{display:flex;flex-wrap:wrap;gap:7px}
.chips span{font-family:'Space Mono',monospace;font-size:12px;border:2px solid #16130f;border-radius:99px;padding:3px 10px;background:#fffdf7}
%(css)s
</style>%(body)s"""


def render(name, w, h, body, css="", shadow="#ffc531"):
    page = BASE % dict(w=w, h=h, body=body, css=css, shadow=shadow)
    with tempfile.TemporaryDirectory() as tmp:
        src = SRC / f"_{name}.html"
        src.write_text(page, encoding="utf-8")
        png = Path(tmp) / "shot.png"
        subprocess.run(
            [CHROME, "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=2",
             "--default-background-color=00000000", "--virtual-time-budget=8000",
             "--allow-file-access-from-files", f"--window-size={w},{h}",
             f"--screenshot={png}", src.as_uri()],
            check=True, capture_output=True,
        )
        Image.open(png).save(OUT / f"{name}.webp", quality=90, method=6)
        src.unlink()


def chips(tags):
    return '<div class="chips">' + "".join(f"<span>{html.escape(t)}</span>" for t in tags) + "</div>"


def header():
    css = """
.box{background:#132042;color:#f6f1e7}
.copy{position:absolute;left:54px;top:46px}
.mono{color:#ffc531;font-size:14px}
h1{font-size:76px;margin:20px 0 4px}
h1 em{color:#ff6b57}
p{font-size:21px;line-height:1.55;margin-top:18px;color:#efe7d8}
p b{color:#fff}
.blob{position:absolute;right:56px;bottom:-40px;width:270px;height:310px;background:#ffc531;border-radius:135px 135px 0 0;transform:rotate(5deg)}
.me{position:absolute;right:62px;bottom:0;width:250px;height:325px;object-fit:cover;object-position:top;border:3px solid #16130f;border-bottom:0;border-radius:125px 125px 0 0}
.tick{position:absolute;left:-10px;right:-10px;bottom:0;height:44px;background:#ff6b57;color:#16130f;border-top:2.5px solid #16130f;font:700 14px/42px 'Space Mono',monospace;letter-spacing:.14em;white-space:nowrap;padding-left:28px}
"""
    body = """<div class="box"><div class="copy">
<div class="mono">Islamabad, Pakistan</div>
<h1>Syed M. Hamza<br><em>Sultan</em></h1>
<p><b>Voice AI developer.</b> CEO of CiNQ Studios. Founder of Wavia.<br>I find the problem, then build the fix end to end.</p></div>
<div class="blob"></div><img class="me" src="photo-06-hoodie.svg">
<div class="tick">VOICE AI ✦ PYTHON ✦ TYPESCRIPT ✦ WEBSOCKETS ✦ LLMs ✦ RAG ✦ FASTAPI ✦ FLUTTER ✦ REACT</div></div>"""
    render("header", 1000, 440, body, css)


def section(name, num, title, accent):
    css = """
.row{position:absolute;left:2px;bottom:14px;display:flex;align-items:baseline;gap:16px}
.mono{font-size:13px;color:#b83a2a}
h2{font-size:34px}
.bar{position:absolute;left:0;right:0;bottom:2px;height:4px;background:#ff6b57;border-radius:4px}
.pill{position:absolute;inset:4px 0 0 0;background:#f6f1e7;border:2.5px solid #16130f;border-radius:14px}
.row{left:22px}
"""
    body = (f'<div class="pill"></div><div class="row"><span class="mono">{num}</span>'
            f'<h2>{title} <em>{accent}</em></h2></div>')
    render(name, 1000, 72, body, css)


def shot_card(name, image, kicker, title, text, tags, link):
    css = """
img{display:block;width:100%;height:270px;object-fit:cover;object-position:top;border-bottom:2.5px solid #16130f}
.in{padding:18px 22px}
.mono{font-size:11px;color:#b83a2a}
h2{font-size:30px;margin:8px 0 10px}
p{font-size:15.5px;line-height:1.5;color:#4a443a}
.foot{position:absolute;left:22px;right:22px;bottom:18px}
.link{font:700 13px 'Space Mono',monospace;margin-top:12px;color:#2b5cff}
"""
    body = (f'<div class="box"><img src="{image}.webp"><div class="in"><div class="mono">{kicker}</div>'
            f'<h2>{title}</h2><p>{text}</p></div>'
            f'<div class="foot">{chips(tags)}<div class="link">{link} →</div></div></div>')
    render(name, 500, 540, body, css)


def wide_card(name, image, kicker, title, text, tags, link):
    css = """
img{position:absolute;right:0;top:0;width:480px;height:100%;object-fit:cover;object-position:left top;border-left:2.5px solid #16130f}
.in{position:absolute;left:30px;top:28px;width:450px}
.mono{font-size:12px;color:#b83a2a}
h2{font-size:42px;margin:10px 0 14px}
p{font-size:17px;line-height:1.55;color:#4a443a}
.foot{position:absolute;left:30px;bottom:24px;width:450px}
.link{font:700 14px 'Space Mono',monospace;margin-top:14px;color:#2b5cff}
"""
    body = (f'<div class="box"><img src="{image}.webp"><div class="in"><div class="mono">{kicker}</div>'
            f'<h2>{title}</h2><p>{text}</p></div>'
            f'<div class="foot">{chips(tags)}<div class="link">{link} →</div></div></div>')
    render(name, 1000, 370, body, css)


def uni_card(name, kicker, title, text, tags, color):
    css = f"""
.top{{height:12px;background:{color};border-bottom:2.5px solid #16130f}}
.in{{padding:18px 22px}}
.mono{{font-size:11px;color:#b83a2a}}
h2{{font-size:27px;margin:9px 0 10px}}
p{{font-size:15.5px;line-height:1.5;color:#4a443a}}
.foot{{position:absolute;left:22px;bottom:18px}}
"""
    body = (f'<div class="box"><div class="top"></div><div class="in"><div class="mono">{kicker}</div>'
            f'<h2>{title}</h2><p>{text}</p></div><div class="foot">{chips(tags)}</div></div>')
    render(name, 500, 225, body, css, shadow=color)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    header()
    section("sec-projects", "01", "My own", "projects")
    section("sec-cinq", "02", "CiNQ products", "I built")
    section("sec-uni", "03", "Best of", "university")
    section("sec-stack", "04", "The", "stack")

    wide_card("wavia", "wavia", "Voice AI engine · Founder", "Wavia",
              "Real-time voice agents that answer calls in English, Urdu, Arabic and Malay. "
              "Callers can interrupt, and each call ends with a transcript and summary. Web calls come first.",
              ["WebSockets", "LLMs", "STT / TTS", "VAD", "FastAPI"], "wavia.hamzicodes.me")
    shot_card("awaaz", "awaaz", "Final year project · with Sameer Hassan", "Awaaz Khata",
              "A voice and bill-photo ledger for Pakistani kiryana shops. Speak or snap a bill, "
              "check the entry, then save it. In development.",
              ["Speech", "Document AI", "Offline-first", "FastAPI"], "awaazkhata.hamzicodes.me")
    shot_card("suno", "suno", "A Wavia project · Voice typing", "SUNO",
              "Voice typing for Urdu and Roman Urdu mixed with English, the way people really talk. "
              "In development.",
              ["Speech", "Python", "Dart", "Offline-first"], "suno.wavia.hamzicodes.me")
    shot_card("phaselock", "phaselock", "Open source · AI agent tooling", "PhaseLock",
              "Phase-gated planning for AI coding agents. A validator checks the evidence "
              "before a phase can close.",
              ["Python", "Validator", "AI agents"], "phaselock.hamzicodes.me")
    shot_card("ctxbank", "ctxbank", "Open source CLI", "CTXbank",
              "Local-first project memory for AI coding agents. A new session carries on where "
              "the last one stopped. No account, no cloud.",
              ["Go", "CLI", "AI agents", "Local-first"], "ctxbank.hamzicodes.me")

    shot_card("inbox", "inbox", "CiNQ product · Retail", "CiNQ Inbox",
              "Answers WhatsApp and Instagram with price and stock from the shop’s own catalog. "
              "Anything unclear goes to the team.",
              ["WhatsApp", "Instagram", "Catalog"], "inbox.cinqstudios.com")
    shot_card("phonekhata", "phonekhata", "CiNQ product · Phone shops", "CiNQ PhoneKhata",
              "Counter POS with every phone tracked by IMEI, trade-ins, split payment, "
              "khata and day close.",
              ["POS", "Inventory", "Khata"], "phonekhata.cinqstudios.com")
    shot_card("tapvee", "tapvee", "CiNQ product · Cafes", "CiNQ Tapvee",
              "One tap or scan at the table opens the menu, Wi-Fi, a stamp card and a waiter call. "
              "Nothing to install.",
              ["NFC / QR", "Menu", "Stamp card"], "tapvee.cinqstudios.com")
    shot_card("rms", "rms", "CiNQ product · Built with a partner", "CiNQ RestaurantOS",
              "Floor, kitchen and till in one system, with a customer app for ordering, "
              "pickup, delivery and loyalty.",
              ["POS", "Kitchen display", "Ordering"], "rms.cinqstudios.com")

    uni_card("uni-ids", "Data science · team of two", "Requirements Classifier",
             "Sorts software requirements by type with TF-IDF and Logistic Regression, served by FastAPI "
             "to a Flutter client.", ["Python", "NLP", "Flutter"], "#2b5cff")
    uni_card("uni-zipify", "Data structures · team of three", "ZIPIFY",
             "Huffman-coding compression and decompression, with a visualiser for character "
             "frequencies and codes.", ["C++", "Qt", "DSA"], "#ff6b57")
    uni_card("uni-plate", "Programming lab · team of two", "Plate &amp; Fork",
             "Desktop recipe and kitchen stock manager with search, a cook timer and local "
             "file storage.", ["C++", "Qt"], "#ffc531")
    uni_card("uni-flappy", "Object-oriented programming · team of three", "Flappy Bird",
             "A clone with its own game loop, gravity, collision detection, scoring and restart.",
             ["C++", "SFML", "OOP"], "#132042")
