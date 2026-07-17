# Earth Observation Satellite Tracker API

A lightweight REST API built with **Python** and **FastAPI** that predicts when Earth Observation satellites (like Sentinel or ISS) will pass over any given geographic coordinate. It fetches real-time orbital data (TLE) and performs astronomical calculations.

## ✨ Features
* **FastAPI Framework:** Fast, modern, and auto-generated interactive documentation.
* **Real-time TLE Fetching:** Dynamically pulls up-to-date satellite orbital elements via `requests`.
* **Orbital Mechanics:** Uses the `Skyfield` library to accurately compute satellite overpass events.
* **Data Validation:** Strict input checking using `Pydantic` models.

---

## 🚀 How to Run the Project Locally

Follow these simple steps to get the API running on your machine:

### 1. Prerequisites
Make sure you have **Python 3.8+** installed on your system.

### 2. Install Required Libraries
Open your terminal and run the following command to install the dependencies:
```bash
pip install fastapi uvicorn skyfield requests
```

### 3. Clone and Navigate to the Project
Save the `main.py` file in a dedicated folder, open your terminal, and navigate into that folder.

### 4. Start the Application Server
Run the local web server using Uvicorn:
```bash
uvicorn main:app --reload
```

### 5. Test the API in Your Browser
Once the server starts, open your browser and navigate to the interactive Swagger UI documentation:
👉 **[http://127.0.0](http://127.0.0)**

---

## 🛠️ How to Use the API Endpoint

1. Expand the **POST** `/next-pass/` endpoint.
2. Click on **"Try it out"**.
3. Provide your geographic coordinates in the JSON body. For example:
```json
{
  "lat": 31.2847,
  "lon": 30.0159,
  "elevation_m": 0
}
```
4. Click **"Execute"** to view the exact dates and times (in UTC) of the upcoming satellite passes in the response body.
