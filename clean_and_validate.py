import json, pathlib, collections
raw=[json.loads(x) for x in open('data/flights_raw_with_quality_issues.jsonl')]
clean=[json.loads(x) for x in open('data/flights_clean.jsonl')]
print('raw_rows',len(raw))
print('clean_rows',len(clean))
print('duplicates_removed',len(raw)-len(clean))
print('unique_flight_ids',len({x['flight_id'] for x in clean}))
print('bad_carrier_codes',sum(x['carrier_code']!=x['carrier_code'].strip().upper() for x in clean))
print('bad_airport_codes',sum(x['origin']!=x['origin'].upper() or x['destination']!=x['destination'].upper() for x in clean))
print('invalid_delay_types',sum(x['arrival_delay_min'] is not None and not isinstance(x['arrival_delay_min'],int) for x in clean))
