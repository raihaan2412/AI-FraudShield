import whois
from datetime import datetime
from flask import Flask, render_template, request
import validators
import cv2
from pyzbar.pyzbar import decode
import numpy as np

app = Flask(__name__, template_folder="Structure")

# -----------------------------
# Brand Spoof Detection
# -----------------------------
def detect_brand_spoof(url):

    brands = [
        "google","facebook","instagram",
        "paypal","amazon","apple",
        "microsoft","bank","netflix"
    ]

    risk = 0

    for brand in brands:

        pattern = brand.replace("o","0").replace("l","1")

        if pattern in url.lower() and brand not in url.lower():
            risk += 40

    return risk


# -----------------------------
# Phishing Keyword Detection
# -----------------------------
def detect_phishing_keywords(url):

    keywords = [
        "login","verify","update",
        "secure","account","password",
        "wallet","banking","confirm"
    ]

    risk = 0

    for word in keywords:
        if word in url.lower():
            risk += 10

    return risk


# -----------------------------
# Suspicious URL Structure
# -----------------------------
def detect_url_structure(url):

    risk = 0

    if url.startswith("http://"):
        risk += 20

    if len(url) > 75:
        risk += 15

    if url.count(".") > 4:
        risk += 20

    numbers = sum(c.isdigit() for c in url)

    if numbers > 5:
        risk += 10

    return risk


# -----------------------------
# URL Shortener Detection
# -----------------------------
def detect_shortener(url):

    shorteners = [
        "bit.ly","tinyurl","t.co",
        "goo.gl","rb.gy","ow.ly"
    ]

    risk = 0

    for short in shorteners:
        if short in url.lower():
            risk += 30

    return risk


# -----------------------------
# Domain Age Detection
# -----------------------------
def detect_domain_age(url):

    risk = 0
    age_text = "Unknown"

    try:

        domain = url.split("//")[-1].split("/")[0]

        info = whois.whois(domain)

        creation_date = info.creation_date

        if isinstance(creation_date, list):
            creation_date = creation_date[0]

        age_days = (datetime.now() - creation_date).days

        age_text = str(age_days) + " days"

        if age_days < 30:
            risk += 40
        elif age_days < 180:
            risk += 20

    except:
        age_text = "Unavailable"

    return risk, age_text


# -----------------------------
# Risk Calculation
# -----------------------------
def calculate_risk(url):

    risk = 0
    url = url.lower()

    risk += detect_brand_spoof(url)
    risk += detect_phishing_keywords(url)
    risk += detect_url_structure(url)
    risk += detect_shortener(url)

    if risk > 100:
        risk = 100

    return risk


# -----------------------------
# Home Page
# -----------------------------
@app.route("/")
def home():

    return render_template(
        "index.html",
        risk=None,
        message="",
        color="green",
        age=None
    )


# -----------------------------
# URL Scanner
# -----------------------------
@app.route("/scan_url", methods=["POST"])
def scan_url():

    risk = 0
    message = ""
    color = "green"
    age_text = "Unknown"

    url = request.form.get("url")

    if url:

        if not validators.url(url):

            message = "INVALID URL"
            risk = 0
            color = "orange"

        else:

            risk = calculate_risk(url)

            age_risk, age_text = detect_domain_age(url)

            risk += age_risk

            if risk <= 30:
                message = "SAFE WEBSITE"
                color = "green"

            elif risk <= 60:
                message = "SUSPICIOUS WEBSITE"
                color = "orange"

            else:
                message = "HIGH RISK PHISHING WEBSITE"
                color = "red"

    return render_template(
        "index.html",
        risk=risk,
        message=message,
        color=color,
        age=age_text
    )


# -----------------------------
# QR Scanner
# -----------------------------
@app.route("/scan_qr", methods=["POST"])
def scan_qr():

    risk = 0
    message = ""
    color = "orange"

    if "qrfile" not in request.files:

        message = "NO FILE UPLOADED"

        return render_template(
            "index.html",
            risk=risk,
            message=message,
            color=color
        )

    file = request.files["qrfile"]

    if file.filename == "":

        message = "PLEASE SELECT A QR IMAGE"

        return render_template(
            "index.html",
            risk=risk,
            message=message,
            color=color
        )

    try:

        file_bytes = file.read()

        nparr = np.frombuffer(file_bytes, np.uint8)

        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        qr = decode(img)

        if not qr:

            message = "NO QR CODE DETECTED"

            return render_template(
                "index.html",
                risk=risk,
                message=message,
                color=color
            )

        url = qr[0].data.decode()

        if not validators.url(url):

            message = "QR DOES NOT CONTAIN A VALID URL"
            risk = 20

        else:

            risk = calculate_risk(url)

            if risk <= 30:
                message = "SAFE QR LINK"
                color = "green"

            elif risk <= 60:
                message = "SUSPICIOUS QR LINK"
                color = "orange"

            else:
                message = "DANGEROUS QR PHISHING LINK"
                color = "red"

    except:

        message = "ERROR READING QR CODE"

    return render_template(
        "index.html",
        risk=risk,
        message=message,
        color=color
    )


# -----------------------------
# Live QR Page
# -----------------------------
@app.route("/live_qr")
def live_qr():
    return render_template("live_qr.html")


# -----------------------------
# Run App
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)