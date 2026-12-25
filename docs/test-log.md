# Test log

| # | What I checked | How | What it showed | What I changed | Evidence |
|---|---|---|---|---|---|
| 1 | Row counts per file | python counts.py (DuckDB, all columns as text) | branches 8; members 832 rows, 800 IDs; items 1200; loans H1 2915 rows, 2886 IDs; H2 3145 rows, 3114 IDs; H2 column order differs | Combine loans by column name; check repeated IDs in Phase 1 | counts.py |
