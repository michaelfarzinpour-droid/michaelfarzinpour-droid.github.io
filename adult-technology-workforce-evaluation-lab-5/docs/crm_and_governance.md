# Salesforce-style data architecture and release controls
This is an offline relational simulation. No Salesforce credentials, org, connector, real exports or SOQL execution. The 35 verified queries are SQLite. Object/field API names below are invented custom objects; adapt to actual org metadata and permissions.

| Hypothetical object | Grain | Key / relationship |
|---|---|---|
| Campus__c | campus | External_Site_ID__c (unique) |
| Contact | person | Learner_External_ID__c (unique, pseudonymized extract) |
| Enrollment__c | enrollment | External_Enrollment_ID__c; Contact__c and Campus__c lookups; cohort, track, modality, completion, credential |
| Followup__c | enrollment × wave | External_Followup_ID__c; Enrollment__c lookup; wave, response flag, employment, earnings |
| Consent__c | contact × purpose × version | Contact__c, purpose, opt-in, effective date; restricted, not included in synthetic extract |

## SOQL templates (not executed)
```sql
SELECT Id, External_Enrollment_ID__c, Contact__r.Learner_External_ID__c,
 Campus__r.External_Site_ID__c, Cohort_Month__c, Modality__c,
 Completion__c, Credential_Earned__c, SystemModstamp
FROM Enrollment__c WHERE SystemModstamp > 2026-11-01T00:00:00Z
 AND SystemModstamp <= 2026-12-01T00:00:00Z ORDER BY SystemModstamp, Id
```
```sql
SELECT Enrollment__r.External_Enrollment_ID__c, Wave__c, Responded__c,
 Employed__c, Annual_Earnings__c, SystemModstamp FROM Followup__c
WHERE SystemModstamp > 2026-11-01T00:00:00Z
 AND SystemModstamp <= 2026-12-01T00:00:00Z ORDER BY SystemModstamp, Id
```
```sql
SELECT Campus__c, COUNT(Id) FROM Enrollment__c GROUP BY Campus__c
```
Use queryMore or Bulk API pagination in actual org; capture UTC high-water mark before extraction; overlap and upsert by immutable external ID plus version; reconcile source/extract counts, explicit deletions/tombstones and late corrections. Advance watermark only after successful validation and approval. Restrict fields and access; do not store contact details in analytical tables. The offline staging example uses a synthetic day watermark, not actual change tracking. Query 33 demonstrates the window predicate.

## Executed staging exercise
12,004 staged rows = 12,000 originals + four duplicate inserts. Four unknown campuses, four invalid cohort months, four credentials without completion and four duplicates were seeded. All 16 flagged, leaving 11,988 accepted and 12 original records requiring source-owner resolution. Do not silently repair; recover via authoritative source, rerun and reconcile before publishing. The V4 clean dataset remains separate. See `crm_staging.csv`, `crm_exceptions.csv`, `crm_quarantine_pass.csv`.

## Governance gates
1. Intake: metric charter, grain, purpose, access roles, lawful basis and consent restrictions reviewed with data owner.
2. Extract: version, watermark, row counts, source metadata and checksum; encryption in transit/at rest in actual environment.
3. Stage: duplicate, referential, range, missingness and logical checks; quarantine; data steward owns resolutions.
4. Release: reproducible code, independent peer check, small-cell suppression (<30), denominator and missingness disclosure, accessible visuals and sign-off.
5. Retention: policy-approved retention and deletion; avoid unnecessary identifiable exports; revoke expired access; audit changes. No actual compliance certification implied.
