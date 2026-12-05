"""Generate deterministic V1 (regular) and V2 (regular + monsoon) datasets."""
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parent
OUT=ROOT/"data"/"raw"; OUT.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(42)
def create(n, monsoon=False):
    cap=rng.uniform(20,100,n); eff=rng.uniform(.16,.22,n); tilt=rng.uniform(10,35,n)
    temp=rng.uniform(22,38,n) if not monsoon else rng.uniform(23,32,n)
    humidity=rng.uniform(30,75,n) if not monsoon else rng.uniform(70,98,n)
    cloud=rng.uniform(5,45,n) if not monsoon else rng.uniform(55,98,n)
    rain=rng.uniform(0,2,n) if not monsoon else rng.uniform(2,30,n)
    ghi=rng.uniform(3.5,7,n) if not monsoon else rng.uniform(1,4.5,n)
    sun=rng.uniform(5,10,n) if not monsoon else rng.uniform(1,6,n)
    energy=cap*ghi*eff*5*(1-cloud/125)*np.exp(-rain/55)*(1-.004*np.maximum(temp-25,0))*(.96+.04*np.cos(np.radians(tilt-25)))
    energy=np.clip(energy+rng.normal(0,max(.7,cap.mean()*.012),n),.1,None)
    return pd.DataFrame({"installed_capacity_kw":cap.round(2),"panel_efficiency":eff.round(4),"panel_tilt_deg":tilt.round(1),"temperature_c":temp.round(1),"humidity_pct":humidity.round(1),"cloud_cover_pct":cloud.round(1),"rainfall_mm":rain.round(2),"ghi_kwh_m2":ghi.round(2),"sunshine_hours":sun.round(1),"energy_kwh":energy.round(2),"condition":"monsoon" if monsoon else "regular"})
v1=create(300); v1["record_id"]=[f"R{i:04d}" for i in range(300)]
v2=pd.concat([v1,create(150,True)],ignore_index=True); v2["record_id"]=[f"R{i:04d}" for i in range(300)]+[f"M{i:04d}" for i in range(150)]
v1.to_csv(OUT/"solar_v1.csv",index=False); v2.to_csv(OUT/"solar_v2.csv",index=False)
print("Created V1: 300 regular records; V2: 450 total records (300 regular + 150 monsoon).")
