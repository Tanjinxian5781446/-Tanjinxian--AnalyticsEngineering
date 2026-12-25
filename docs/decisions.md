# Decisions

| # | Decision | Reason | Source |
|---|---|---|---|
| D1 | DuckDB with Python and SQL | [my reason needed] | my choice |
| D2 | Four business questions (activity, utilisation, engagement, overdue and exposure) | Chosen on three tests. Business relevance: what decision can the question help management make? Data availability: can the existing data really answer it? Analytical reliability: is the KPI accurate, and could it mislead management? | my criteria (translated to English), questions from a plan I brought |
| D3 | Cut-off date 2026-02-12 | Latest date in the data, so every recorded return is used | suggested by Claude, I accepted |
| D4 | Cross-branch = loan branch differs from member home branch | [my reason needed] | suggested by Claude, I accepted |
| D5 | Keep unknown IDs and members/items with no loans (join from the side that must be kept) | Inner joins would drop them | suggested by Claude, accepted with the plan |
