from fastapi import FastAPI, HTTPException
from skyfield.api import Topos, load, EarthSatellite
import requests
from pydantic import BaseModel
from datetime import datetime

app = FastAPI(title="Earth Observation Satellite Tracker")

# TLE for Sentinel-2A (example)
TLE_URL = "https://celestrak.org"

class LocationRequest(BaseModel):
    lat: float
    lon: float
    elevation_m: float = 0.0

@app.post("/next-pass/")
def get_next_satellite_pass(request: LocationRequest):
    # Fetch latest TLE data
    try:
        response = requests.get(TLE_URL)
        response.raise_for_status()
        lines = response.text.strip().split('\r\n')
        
        # Parse first satellite from the catalog (e.g., Sentinel-2A)
        sat_name = lines[0]
        line1 = lines[1]
        line2 = lines[2]
    except Exception:
        raise HTTPException(status_code=503, detail="Failed to fetch TLE satellite data")

    # Load time scale and satellite object
    ts = load.timescale()
    satellite = EarthSatellite(line1, line2, sat_name, ts)
    
    # Define observer's location (Al Maamourah, Egypt is approx 31.2 N, 30.0 E)
    observer = Topos(latitude_degrees=request.lat, longitude_degrees=request.lon, elevation_m=request.elevation_m)
    
    # Calculate passes for the next 24 hours
    t0 = ts.now()
    t1 = ts.utc(t0.utc.year, t0.utc.month, t0.utc.day + 1)
    t, events = satellite.find_events(observer, t0, t1)
    
    passes = []
    for ti, event in zip(t, events):
        name = ('rise', 'culminate', 'set')[event]
        if name == 'rise':
            passes.append({
                "satellite": sat_name,
                "event": "Overhead Pass Starts",
                "time_utc": ti.utc_strftime('%Y-%m-%d %H:%M:%S')
            })

    if not passes:
        return {"message": "No satellite passes predicted for the next 24 hours in this location."}

    return {"location": {"lat": request.lat, "lon": request.lon}, "next_passes": passes}
