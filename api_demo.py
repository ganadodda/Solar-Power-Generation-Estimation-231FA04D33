import requests
BASE="http://127.0.0.1:8000"
print("HEALTH:", requests.get(BASE+"/health",timeout=5).json())
common={"installed_capacity_kw":50,"panel_efficiency":0.19,"panel_tilt_deg":25,
        "temperature_c":30,"humidity_pct":55,"cloud_cover_pct":20,
        "rainfall_mm":0,"ghi_kwh_m2":5.8,"sunshine_hours":8}
regular=requests.post(BASE+"/predict",json=common,timeout=5)
monsoon=requests.post(BASE+"/predict",json={**common,"temperature_c":27,"humidity_pct":90,
    "cloud_cover_pct":85,"rainfall_mm":12,"ghi_kwh_m2":2.4,"sunshine_hours":3},timeout=5)
print("REGULAR:",regular.status_code,regular.json())
print("MONSOON:",monsoon.status_code,monsoon.json())
