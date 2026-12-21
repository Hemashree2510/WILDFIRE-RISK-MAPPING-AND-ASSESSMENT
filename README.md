# 🔥 Wildfire Risk Mapping and Assessment

## 📌 Project Overview

Wildfire Risk Mapping and Assessment is a web-based application designed to detect forest fires and evaluate wildfire risk using Machine Learning and Fuzzy Logic techniques.

The system allows users to upload forest images and analyze environmental conditions such as temperature, humidity, and wind speed to identify potential wildfire risks.

It also provides wildfire statistics, including active fires, acres burned, fire containment percentage, and district-wise fire reports.

The main objective of this project is to support early wildfire detection, risk assessment, and better environmental monitoring.

## 🎯 Objectives

- Detect forest fires from uploaded images using a CNN-based deep learning model.
- Assess wildfire risk based on temperature, humidity, and wind speed.
- Classify wildfire risk into Low, Medium, and High categories using Fuzzy Logic.
- Analyze historical wildfire records based on the selected state.
- Display wildfire statistics to support monitoring and assessment.
- Provide a simple web interface for wildfire analysis.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application development |
| TensorFlow / Keras | Deep learning model |
| CNN | Forest fire image classification |
| Fuzzy Logic | Wildfire risk assessment |
| NumPy | Numerical operations |
| Pandas | Dataset processing |
| HTML | Web page structure |
| CSS | Web page styling |

## ⚙️ Project Modules

### 1. Forest Fire Detection
- Accepts forest images uploaded by users.
- Uses a trained CNN model to classify images.
- Identifies whether fire is detected or not detected.

### 2. Wildfire Risk Assessment
- Takes temperature, humidity, and wind speed as inputs.
- Applies Fuzzy Logic to calculate a risk score.
- Categorizes the risk into:
  - 🟢 Low Risk
  - 🟡 Medium Risk
  - 🔴 High Risk

### 3. Wildfire Data Analysis
- Analyzes historical wildfire records.
- Displays the number of active fires.
- Calculates total acres burned.
- Calculates the average fire containment percentage.
- Provides district-wise wildfire statistics.

### 4. Web Application
- Developed using Flask.
- Provides an interface for entering environmental parameters.
- Allows image uploads.
- Displays fire detection and risk assessment results.

## 📂 Project Structure

```text
WILDFIRE-RISK-MAPPING-AND-ASSESSMENT/
│
├── app.py
├── train_model.py
├── wildfire_model.h5
│
├── templates/
│   ├── index.html
│   ├── form.html
│   └── result.html
│
├── uploads/
│
├── train/
│   ├── fire/
│   └── no fire/
│
└── test/
    ├── fire/
    └── no fire/
```

## 🚀 How to Run the Project

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### Step 2: Navigate to the Project Folder

```bash
cd WILDFIRE-RISK-MAPPING-AND-ASSESSMENT
```

### Step 3: Install Required Libraries

```bash
pip install flask numpy pandas tensorflow pillow
```

### Step 4: Configure the Dataset

Place the historical wildfire CSV dataset in the project directory and update its file path in `app.py`.

### Step 5: Run the Application

```bash
python app.py
```

### Step 6: Open the Application

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 📊 Expected Output

The application provides:

- Forest fire detection results.
- Wildfire risk classification.
- Environmental parameter analysis.
- Active wildfire statistics.
- Total acres burned.
- Fire containment percentage.
- District-wise wildfire reports.

## 🌍 Real-World Applications

- Forest fire monitoring.
- Environmental protection.
- Early wildfire risk assessment.
- Forest management.
- Disaster management and planning.

## 🔮 Future Enhancements

- Integration with real-time weather data.
- Interactive geographical wildfire risk maps.
- Satellite image-based fire detection.
- Real-time wildfire alerts and notifications.
- Improved prediction accuracy using advanced deep learning models.

## 👩‍💻 Project Category

**Domain:** Machine Learning | Deep Learning | Web Development | Environmental Monitoring

**Project Type:** Web-Based Wildfire Detection and Risk Assessment System
