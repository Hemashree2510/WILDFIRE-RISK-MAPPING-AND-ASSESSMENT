from flask import Flask, render_template, request, send_from_directory
import numpy as np
import pandas as pd
import os
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Load CNN model
model = load_model("wildfire_model.h5")

# Load dataset
data = pd.read_csv(r"C:\HEMASHREE G\win2025-2026\SCT\Project\wildfire_project\FOREST_FIRE_DATASET\wildfires.csv")

# ------------------ FUZZY LOGIC ------------------
def fuzzy_risk(temp, humidity, wind):
    temp = float(temp)
    humidity = float(humidity)
    wind = float(wind)

    # Temperature
    if temp < 20:
        t = 0.2
    elif temp < 35:
        t = 0.6
    else:
        t = 1.0

    # Humidity (inverse)
    if humidity > 70:
        h = 0.2
    elif humidity > 40:
        h = 0.6
    else:
        h = 1.0

    # Wind
    if wind < 10:
        w = 0.3
    elif wind < 25:
        w = 0.6
    else:
        w = 1.0

    score = (t + h + w) / 3

    if score < 0.4:
        return "🟢 Low Risk"
    elif score < 0.7:
        return "🟡 Medium Risk"
    else:
        return "🔴 High Risk"

# ------------------ ROUTES ------------------

@app.route("/")
def form():
    return render_template("form.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    state = request.form["state"]
    temperature = request.form["temperature"]
    humidity = request.form["humidity"]
    wind = request.form["wind"]
    lat = request.form["latitude"]
    lon = request.form["longitude"]

    file = request.files["image"]

    prediction = ""
    filename = ""
    risk_level = ""

    # ---------- CNN IMAGE PREDICTION ----------
    if file:
        filename = file.filename
        path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(path)

        img = image.load_img(path, target_size=(128,128))
        img_array = image.img_to_array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)

        pred = model.predict(img_array)

        if pred[0][0] > 0.5:
            prediction = "✅ No Fire Detected"
        else:
            prediction = "🔥 Fire Detected"

    # ---------- FUZZY RISK ----------
    risk_level = fuzzy_risk(temperature, humidity, wind)

    # ---------- DATA ANALYSIS ----------
    state_data = data[data["STATE"] == state]

    active_fires = state_data['CONT_DATE'].isnull().sum()
    acres_burned = int(state_data['FIRE_SIZE'].sum())
    contained = state_data['CONT_DATE'].notnull().sum()

    avg_contained = round((contained/len(state_data))*100,2) if len(state_data)>0 else 0

    district_counts = state_data["COUNTY"].value_counts().to_dict() if "COUNTY" in state_data.columns else {}

    return render_template(
        "result.html",
        prediction=prediction,
        risk_level=risk_level,
        filename=filename,
        state=state,
        temperature=temperature,
        humidity=humidity,
        wind=wind,
        lat=lat,
        lon=lon,
        active_fires=active_fires,
        acres_burned=acres_burned,
        avg_contained=avg_contained,
        district_counts=district_counts
    )


@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(app.config["UPLOAD_FOLDER"], filename)


if __name__ == "__main__":
    app.run(debug=True)