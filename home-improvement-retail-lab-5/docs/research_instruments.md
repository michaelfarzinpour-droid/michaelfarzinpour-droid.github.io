# Sample research instruments | fictional, not fielded
## Survey programming specification
- Welcome: describe purpose, voluntary participation, 8–10 minutes, confidentiality, consent; exit if no consent. No actual survey recruitment.
- S1 age 18+? No → terminate. S2 shopped home improvement in last 90 days? No → terminate. S3 primary role DIY homeowner/renter, professional purchasing for work, customer hiring installer (DIFM); force one, record quota group. S4 region West/South/Midwest/Northeast. S5 recent category (six categories). S6 last channel store/web/app; if other route to screen review.
- Q1 How satisfied were you overall with your most recent shopping experience? Very dissatisfied / somewhat dissatisfied / neutral / somewhat satisfied / very satisfied; top-two binary `satisfied`. Q2 rate availability, price value, associate expertise, fulfillment reliability, digital ease on 1–5 anchored very poor–excellent; include not applicable for real survey (synthetic dataset assumes all rated). Randomize item order. Q3 likelihood to shop again, 1–5; top-two `repurchase_intent`. Q4 likelihood to recommend 0–10; NPS = %9–10 minus %0–6.
- Q5 Project type and stage (planning, sourcing, execution, completion). Q6 Unmet needs (multi-select: stock, pickup, price, guidance, delivery, returns, other). Q7 Tell us what would make your next project easier (open end). Q8 Loyalty membership, yes/no/unsure. Q9 Estimated project spend bands and competitive shopping (optional). Q10 attention check: choose “somewhat satisfied” for this item. Record start/end, duplicate ID, device and routing checks. Terminate or flag according to approved protocol; no speed-only automatic rule in production without review.
- Optional concept module: one random offer from $39/$49/$59/$69/$79 for an illustrative project kit, then “would you buy at this price?” yes/no; no false scarcity. Choice tasks: show two kit profiles with price, stock assurance, pickup, guidance; choose A/B; randomize left/right. MaxDiff: show four of six features; choose most/least important; prohibit same best/worst; check exposure counts.

## Moderation guide (45 minutes, proposed)
1. Intro/consent (5): voluntary, no names or employer details; permission to record separately.
2. Recent project reconstruction (8): what triggered the project, shopping list, time constraints, who chose retailer?
3. Journey map (10): research → stock check → shopping → pickup/delivery → install → returns; probe specific actions and unmet needs without leading.
4. Tradeoffs (10): compare reliability, price clarity and expert help; Pro probes crew downtime and bulk availability; DIY probes confidence; DIFM probes scheduling and installation.
5. Concept feedback (8): show neutral stock-confidence/ready-notification concept, what is unclear, when would it fail, what would make it credible?
6. Close (4): summarize, invite correction and additional needs. Recruit separate segment groups; document dissenting cases, not only favorable feedback.

## Coding guide
Single dominant theme per excerpt for this demonstration; actual research may need multi-label coding. Stock certainty = missing/inaccurate stock; pickup friction = ready timing/queues; price clarity = unclear totals/discount terms; expert guidance = compatibility or install advice. Code “other” if none; do not infer motives. Two independent coders, reconcile after measuring agreement; retain both original codes and adjudicated label. Synthetic excerpts and second codes are scripted, not real participants or actual coder performance.
