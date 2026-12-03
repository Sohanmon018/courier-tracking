
from flask import Flask, render_template, request, send_from_directory
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("TRACKCOURIER_API_KEY")
API_URL = "https://api.trackcourier.io/v1/track"


# Google Search Console verification
@app.route("/google850c5ce70dd42417.html")
def google_verification():
    return send_from_directory(
        app.root_path,
        "google850c5ce70dd42417.html"
    )


def get_tracking_data(tracking_number):
    if not API_KEY:
        return None, "API key is missing"

    try:
        response = requests.get(
            API_URL,
            params={
                "courier": "dtdc",
                "tracking_number": tracking_number
            },
            headers={"X-API-Key": API_KEY},
            timeout=30
        )

        response.raise_for_status()
        return response.json(), None

    except requests.exceptions.RequestException as e:
        return None, f"Tracking request failed: {e}"

    except ValueError:
        return None, "Invalid API response"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/track", methods=["POST"])
def track():
    tracking_number = request.form.get(
        "tracking_number", ""
    ).strip()

    if not tracking_number:
        return render_template(
            "index.html",
            error="Please enter tracking number"
        )

    return get_tracking_page(tracking_number)


@app.route("/track/<tracking_number>", methods=["GET"])
def public_track(tracking_number):
    tracking_number = tracking_number.strip()

    if not tracking_number:
        return render_template(
            "index.html",
            error="Invalid tracking number"
        )

    return get_tracking_page(tracking_number)


def get_tracking_page(tracking_number):
    result, error = get_tracking_data(tracking_number)

    return render_template(
        "index.html",
        result=result,
        error=error,
        tracking_number=tracking_number
    )


if __name__ == "__main__":
    app.run(debug=True)
