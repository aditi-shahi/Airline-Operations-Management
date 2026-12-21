"""Reproducible synthetic airline operations data generator (seed 2026).
This is a teaching dataset, NOT actual BTS or airline performance data.
"""
import random, json, csv, os
from datetime import datetime, timedelta
random.seed(2026)
os.makedirs('data',exist_ok=True)
carriers=['AX','BL','CR','DV','EF','GT']
carrier_names={'AX':'AeroX','BL':'BlueLine Air','CR':'Crown Regional','DV':'DeltaVista','EF':'EagleFly','GT':'GlobeTransit'}
airports=['ATL','BOS','CLT','DFW','DEN','JFK','LAX','MIA','ORD','SEA','SFO','IAD']
carrier_delay={'AX':13,'BL':19,'CR':24,'DV':16,'EF':11,'GT':21}
rows=[]; start=datetime(2025,10,1)
for i in range(1,6001):
    date=start+timedelta(days=random.randint(0,364)); carrier=random.choice(carriers); origin,dest=random.sample(airports,2)
    route_risk=6 if origin in ['JFK','ORD','ATL'] or dest in ['JFK','ORD','ATL'] else 0
    season=7 if date.month in [12,1,2,7,8] else 0
    cancelled=1 if random.random() < (0.018 + (0.008 if date.month in [12,1] else 0)) else 0
    diverted=1 if not cancelled and random.random()<0.006 else 0
    if cancelled or diverted: dep_delay=arr_delay=None; on_time=None
    else:
        raw=random.gauss(carrier_delay[carrier]+route_risk+season,24); arr_delay=int(round(raw)); dep_delay=int(round(raw*0.72+random.gauss(1,8))); on_time=arr_delay<=15
    rows.append({'flight_id':f'F{i:05d}','flight_date':date.strftime('%Y-%m-%d'),'year':date.year,'month':date.month,'carrier_code':carrier,'carrier_name':carrier_names[carrier],'flight_number':random.randint(100,9999),'origin':origin,'destination':dest,'scheduled_flights':1,'cancelled':cancelled,'diverted':diverted,'departure_delay_min':dep_delay,'arrival_delay_min':arr_delay,'on_time':on_time})
raw=[dict(x) for x in rows]
for j in range(0,20): raw[j]['carrier_code']=' '+raw[j]['carrier_code'].lower()+' '
for j in range(20,30): raw[j]['origin']=raw[j]['origin'].lower()
for j in range(30,40): raw[j]['flight_number']=str(raw[j]['flight_number'])
for j in range(40,45): raw[j]['arrival_delay_min']='' if raw[j]['arrival_delay_min'] is None else str(raw[j]['arrival_delay_min'])
raw += [dict(raw[k]) for k in range(50,55)]
def jsonl(path,data):
    with open(path,'w') as f:
        for x in data: f.write(json.dumps(x)+'\n')
jsonl('data/flights_raw_with_quality_issues.jsonl',raw)
seen=set(); clean=[]
for x in raw:
    r=dict(x); r['carrier_code']=str(r['carrier_code']).strip().upper(); r['origin']=str(r['origin']).strip().upper(); r['destination']=str(r['destination']).strip().upper(); r['flight_number']=int(r['flight_number'])
    if r['flight_id'] in seen: continue
    seen.add(r['flight_id'])
    for k in ['departure_delay_min','arrival_delay_min']:
        r[k]=None if r[k] in ['',None] else int(r[k])
    if r['cancelled'] or r['diverted']: r['departure_delay_min']=None; r['arrival_delay_min']=None; r['on_time']=None
    else: r['on_time']=r['arrival_delay_min']<=15
    clean.append(r)
jsonl('data/flights_clean.jsonl',clean)
with open('data/flights_clean.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=clean[0].keys()); w.writeheader(); w.writerows(clean)
print('Raw records:',len(raw),'Clean records:',len(clean),'Duplicates removed:',len(raw)-len(clean))
