# Phase 0 mapping (draft, to be confirmed by Phase 1 profile)

Primary question: How can the community library service improve operational performance, optimise inventory allocation, enhance member engagement and manage overdue-related financial exposure using its 2025 borrowing data?

| Question | Metric and formula | Source table.columns | Silver | Gold (one row =) | Chart |
|---|---|---|---|---|---|
| BQ1 activity | loans = count of loan_id | loans.loan_id, branch_id, loan_date | silver_loans | gold_branch_flow_monthly (month x loan branch x member home branch) | monthly line, branch bar |
| BQ1 cross-branch | loans where loan branch <> member home branch / loans with a known member | loans.branch_id; members.home_branch_id | silver_loans, silver_members | gold_branch_flow_monthly | heatmap |
| BQ2 utilisation | loans per item = loans / items; share borrowed = items with 1+ loan / items | items.item_id, category, home_branch_id; loans.item_id | silver_items, silver_loans | gold_item_utilisation (item) | category / branch bar |
| BQ3 engagement | active rate = members with 1+ loan / all members; loans per active member | members.member_id, age_band, membership_type; loans.member_id | silver_members, silver_loans | gold_member_engagement (member) | segment bar |
| BQ3 preference | loans by age band and category | members.age_band; items.category | silver_loans, silver_members, silver_items | gold_segment_category (age band x category) | heatmap |
| BQ4 overdue | overdue = returned after due_date, or no return_date and due_date before cut-off; rate = overdue loans / all loans | loans.due_date, return_date, fine_charged | silver_loans | gold_loan_risk (loan) | rate by branch, segment, category |
| BQ4 exposure | sum of replacement_cost for overdue loans not returned; count missing costs | items.replacement_cost | silver_items, silver_loans | gold_loan_risk | exposure by ageing: 1-30, 31-90, 90+ days |

Notes
- BQ2 "branch" = item home branch. BQ1 and BQ4 "branch" = loan branch.
- Unknown member or item IDs in loans are kept and labelled Unknown.
- Members who joined during 2025 had less time to borrow (limitation to check).

## Business questions (final wording)

- BQ1: How does borrowing activity vary across branches and time periods, including cross-branch usage?
- BQ2: Which branches and item categories exhibit high or low inventory utilisation, and where should resource allocation be reviewed?
- BQ3: How do member engagement, borrowing frequency and preferences vary across demographic and membership segments?
- BQ4: Which branches, member segments and item categories exhibit the highest overdue rates and potential financial exposure?
