#!/usr/bin/env python3
"""
HAIR FAIR - local salon website
Run: python hair_fair.py
Then open: http://127.0.0.1:8000

No third-party Python packages are required.
Edit SALON_PHONE and the service prices below before publishing.
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import quote
import threading
import webbrowser

SALON_NAME = "HAIR FAIR"
SALON_ADDRESS = "Near Ganpati Mandir, Titwala East, Maharashtra, India"
SALON_PHONE = "7700080762"  # Add WhatsApp number with country code, digits only, e.g. 919876543210

SERVICES = [
    ("Haircut", "Classic and modern styles", "120"),
    ("Beard Styling", "Neat trims and sharp shaping", "80"),
    ("Shaving", "A clean, comfortable shave", "80"),
    ("Facial", "A refreshing grooming experience", "500"),
    ("Hair Colour", "Refresh your look", "200"),
    ("Hair Spa", "Hair care and relaxation", "500"),
]

def make_page():
    service_cards = "\n".join(
        f"""
        <article class="service">
          <div class="service-icon">✂</div>
          <h3>{name}</h3>
          <p>{description}</p>
          <strong>{price}</strong>
        </article>"""
        for name, description, price in SERVICES
    )

    maps_url = "https://www.google.com/maps/search/?api=1&query=" + quote(SALON_ADDRESS)
    if SALON_PHONE.strip():
        booking_url = "https://wa.me/" + "".join(ch for ch in SALON_PHONE if ch.isdigit()) + "?text=" + quote(
            "Hello HAIR FAIR, I would like to book an appointment."
        )
        booking_link = f'<a class="button" href="{booking_url}" target="_blank" rel="noopener">Book on WhatsApp</a>'
        contact_phone = f'<p><b>Phone / WhatsApp:</b> <a href="tel:{SALON_PHONE}">{SALON_PHONE}</a></p>'
    else:
        booking_link = '<a class="button" href="#contact">Contact us to book</a>'
        contact_phone = '<p><b>Phone / WhatsApp:</b> Add your number in the Python file.</p>'

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="HAIR FAIR salon near Ganpati Mandir, Titwala East. Haircuts, beard styling and grooming.">
<title>HAIR FAIR | Salon in Titwala East</title>
<style>
:root {{ --gold:#d8b36a; --dark:#101010; --panel:#1b1a18; --muted:#c2bbb0; }}
* {{ box-sizing:border-box; }}
html {{ scroll-behavior:smooth; }}
body {{ margin:0; background:var(--dark); color:#f8f4ec; font-family:Arial,Helvetica,sans-serif; }}
a {{ color:inherit; }}
header {{ display:flex; justify-content:space-between; align-items:center; gap:16px; padding:20px 7%; border-bottom:1px solid #37332b; }}
.brand {{ color:var(--gold); font-size:25px; font-weight:900; letter-spacing:4px; }}
.brand small {{ display:block; color:#aaa095; font-size:9px; letter-spacing:2px; margin-top:5px; }}
nav {{ display:flex; flex-wrap:wrap; gap:20px; }}
nav a {{ text-decoration:none; font-size:13px; color:#eee; }}
nav a:hover {{ color:var(--gold); }}
.hero {{ padding:90px 8%; min-height:480px; display:flex; align-items:center; background:
linear-gradient(90deg,rgba(10,10,10,.98),rgba(10,10,10,.78),rgba(10,10,10,.45)),
url('https://images.unsplash.com/photo- barber-shop') center/cover; }}
.hero-inner {{ max-width:650px; }}
.eyebrow {{ color:var(--gold); letter-spacing:3px; font-size:12px; font-weight:bold; }}
h1 {{ font-family:Georgia,serif; font-size:clamp(42px,7vw,76px); line-height:1.05; margin:18px 0; }}
.gold {{ color:var(--gold); }}
.hero p {{ color:var(--muted); line-height:1.8; max-width:510px; }}
.button {{ display:inline-block; margin:12px 10px 0 0; padding:14px 20px; border-radius:4px; background:var(--gold); color:#17130c; font-weight:bold; text-decoration:none; }}
.button.secondary {{ background:transparent; border:1px solid var(--gold); color:var(--gold); }}
section {{ padding:65px 8%; }}
.section-title {{ font-family:Georgia,serif; font-size:36px; margin:10px 0; }}
.intro {{ color:var(--muted); line-height:1.7; }}
.services {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(210px,1fr)); gap:16px; margin-top:28px; }}
.service {{ background:var(--panel); border:1px solid #39352e; border-radius:9px; padding:23px; }}
.service-icon {{ color:var(--gold); font-size:28px; }}
.service h3 {{ margin:13px 0 8px; }}
.service p {{ color:var(--muted); font-size:14px; line-height:1.5; }}
.service strong {{ color:var(--gold); font-size:14px; }}
.dark-section {{ background:#191714; }}
.features {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(180px,1fr)); gap:18px; margin-top:25px; }}
.feature {{ padding:18px; border-left:2px solid var(--gold); background:#211f1b; }}
.booking {{ text-align:center; background:linear-gradient(135deg,#292116,#17130f); }}
.booking p {{ color:var(--muted); }}
.contact-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:25px; margin-top:25px; }}
.contact-card {{ background:var(--panel); border:1px solid #39352e; border-radius:8px; padding:22px; }}
.contact-card p {{ color:var(--muted); line-height:1.7; }}
footer {{ text-align:center; padding:28px; border-top:1px solid #38332a; color:#aaa095; font-size:12px; }}
@media(max-width:650px) {{ header {{ align-items:flex-start; flex-direction:column; }} nav {{ gap:13px; }} .hero {{ padding:70px 7%; }} section {{ padding:52px 7%; }} }}
</style>
</head>
<body>
<header>
  <div class="brand">HAIR FAIR<small>STYLE • GROOMING • CONFIDENCE</small></div>
  <nav>
    <a href="#home">Home</a><a href="#services">Services</a><a href="#about">About</a><a href="#contact">Contact</a>
  </nav>
</header>

<main>
<section class="hero" id="home">
  <div class="hero-inner">
    <div class="eyebrow">WELCOME TO HAIR FAIR</div>
    <h1>Your Style.<br><span class="gold">Your Identity.</span></h1>
    <p>Fresh haircuts, beard grooming and a friendly salon experience in Titwala East. Come in for your next fresh look.</p>
    {booking_link}
    <a class="button secondary" href="#services">Explore Services</a>
  </div>
</section>

<section id="services">
  <div class="eyebrow">LOOK YOUR BEST</div>
  <h2 class="section-title">Our Services</h2>
  <p class="intro">Choose a service and ask us for the latest price.</p>
  <div class="services">{service_cards}</div>
</section>

<section class="dark-section" id="about">
  <div class="eyebrow">ABOUT US</div>
  <h2 class="section-title">A Fresh Look Starts Here.</h2>
  <p class="intro">HAIR FAIR is your neighbourhood salon near Ganpati Mandir, Titwala East. We aim to make every visit comfortable and help you leave feeling confident. Add your own salon story and team details here.</p>
  <div class="features">
    <div class="feature">✂️ &nbsp; Hair and grooming</div>
    <div class="feature">✨ &nbsp; Friendly service</div>
    <div class="feature">📍 &nbsp; Convenient Titwala East location</div>
  </div>
</section>

<section class="booking">
  <div class="eyebrow">TIME FOR A NEW LOOK?</div>
  <h2 class="section-title">Visit HAIR FAIR</h2>
  <p>Contact the salon to check availability and arrange your visit.</p>
  {booking_link}
</section>

<section id="contact">
  <div class="eyebrow">FIND US</div>
  <h2 class="section-title">Contact & Location</h2>
  <div class="contact-grid">
    <div class="contact-card"><h3>Our Address</h3><p>{SALON_ADDRESS}</p><a class="button" href="{maps_url}" target="_blank" rel="noopener">Open in Google Maps</a></div>
    <div class="contact-card"><h3>Get in Touch</h3>{contact_phone}<p>Opening hours: Please contact us to confirm.</p></div>
  </div>
</section>
</main>
<footer>© 2026 HAIR FAIR · Titwala East · Look Good. Feel Confident.</footer>
</body>
</html>"""


class SalonHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            page = make_page().encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(page)))
            self.end_headers()
            self.wfile.write(page)
        else:
            self.send_error(404, "Page not found")

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args))


def main():
    host, port = "0.0.0.0", 8000
    server = HTTPServer((host, port), SalonHandler)
    url = f"http://{host}:{port}"
    print("=" * 52)
    print("HAIR FAIR website is running!")
    print(f"Open this address in your browser: {url}")
    print("Press Ctrl+C to stop the website.")
    print("=" * 52)
    threading.Timer(1.0, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping HAIR FAIR website...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
