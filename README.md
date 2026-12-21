# Assignment 2 — Airline Operations Analysis

**Student:** Aditi Shahi  
**Section:** L  
**Roll No.:** 075063

MongoDB airline operations assignment using an original synthetic flight-level dataset. The records are not actual BTS observations; BTS sources are cited only for field concepts and the 15-minute punctuality convention.

## Data files
- `data/flights_raw_with_quality_issues.jsonl`: intentionally imperfect raw input.
- `data/flights_clean.jsonl`: cleaned MongoDB import file.
- `data/flights_clean.csv`: cleaned data in CSV form.

## Import and run
```bash
mongoimport --db airline_ops_db --collection flights --file data/flights_clean.jsonl
mongosh < scripts/assignment2_queries.js
```

To regenerate the data, run `python scripts/generate_synthetic_flights.py`, then `python scripts/clean_and_validate.py`.

Cleaned rows: 6000. Raw rows: 6005. Duplicates removed: 5. See `outputs/verified_summary.json`.

## References
- https://www.transtats.bts.gov/DatabaseInfo.asp?QO_VQ=EFD
- https://www.bts.gov/topics/airline-time-tables