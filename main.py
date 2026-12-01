#!/usr/bin/env python3
"""Summarize timestamped weather-station CSV data."""
import argparse, csv, datetime as dt, io, json, sys
from collections import defaultdict
from pathlib import Path

REQUIRED={"timestamp","temp_c","humidity_pct","rain_mm"}

def analyze_csv(text):
    reader=csv.DictReader(io.StringIO(text))
    missing=REQUIRED-set(reader.fieldnames or [])
    if missing: raise ValueError("Missing columns: "+", ".join(sorted(missing)))
    days=defaultdict(list); errors=[]
    for line,row in enumerate(reader,2):
        try:
            stamp=dt.datetime.fromisoformat(row["timestamp"].strip().replace("Z","+00:00"))
            temp=float(row["temp_c"]); humidity=float(row["humidity_pct"]); rain=float(row["rain_mm"])
            if not -100 <= temp <= 70: raise ValueError("temperature outside accepted sensor range (-100..70 C)")
            if not 0 <= humidity <= 100: raise ValueError("humidity must be between 0 and 100")
            if rain < 0: raise ValueError("rainfall cannot be negative")
            days[stamp.date().isoformat()].append((temp,humidity,rain))
        except (ValueError,TypeError,AttributeError) as exc:
            errors.append({"line":line,"message":str(exc)})
    daily=[]
    for day,rows in sorted(days.items()):
        temps=[r[0] for r in rows]; hums=[r[1] for r in rows]
        daily.append({"date":day,"observations":len(rows),"temp_min_c":min(temps),
          "temp_max_c":max(temps),"temp_mean_c":sum(temps)/len(temps),
          "humidity_mean_pct":sum(hums)/len(hums),"rain_total_mm":sum(r[2] for r in rows)})
    return {"valid_rows":sum(len(v) for v in days.values()),"invalid_rows":errors,"daily":daily}

def main(argv=None):
    p=argparse.ArgumentParser(description="Summarize weather station CSV data.")
    p.add_argument("csv_file",type=Path); p.add_argument("--json",action="store_true")
    a=p.parse_args(argv)
    try:
        result=analyze_csv(a.csv_file.read_text(encoding="utf-8-sig"))
        if a.json: print(json.dumps(result,indent=2))
        else:
            for d in result["daily"]:
                print(f"{d['date']}: {d['temp_min_c']:.1f}..{d['temp_max_c']:.1f} C, "
                      f"mean {d['temp_mean_c']:.1f} C, rain {d['rain_total_mm']:.1f} mm")
            print(f"Valid rows: {result['valid_rows']}; invalid rows: {len(result['invalid_rows'])}")
        return 1 if result["invalid_rows"] else 0
    except (OSError,UnicodeError,ValueError) as exc:
        print(f"error: {exc}",file=sys.stderr); return 2

if __name__=="__main__": raise SystemExit(main())
