---
name: clause-extractor
description: Extract the key terms of a commercial loan or credit agreement into a fixed table (borrower role, facility amount, currency, interest rate or margin, maturity date, repayment, fees, financial covenants), each with the clause it came from and a confidence score, and flag low-confidence or missing fields for a person. Use for loan agreement review, term sheet checks, contract data entry, covenant tracking or any "pull the terms out of this contract" task.
---

# Clause extractor

## Inputs
- The agreement text or the clause map from contract-intake.
- The field list. Default: borrower (role or masked name), facility amount, currency, interest rate or margin and benchmark, maturity date, repayment profile, commitment and other fees, financial covenants (with test levels), governing law.
- A confidence threshold (default 0.85). Fields below it go to a person.

## Steps
1. For each field, find the clause that states it. Quote the exact words, then give the value in a clean format (amounts as numbers with currency, dates as YYYY-MM-DD, rates as percent).
2. Record the clause number for every value. A value without a clause number is not allowed.
3. Score confidence from 0 to 1: 0.95 when one clause states it plainly; lower when the value is defined across several clauses, depends on a schedule, or conflicts with another clause; 0 when not found.
4. Mark a field MISSING when no clause states it. Never guess or fill a typical market value.
5. Flag every field below the threshold, and every conflict between two clauses, for review.
6. Count fields: filled with high confidence, flagged, missing.

## Output
- Term table: field, value, clause, quote, confidence, status (OK / CHECK / MISSING).
- Review list: only the CHECK and MISSING fields.
- Counts.

## Example (EXAMPLE numbers, three sample loans, five fields each)

| Loan | Amount | Rate | Maturity | Covenant | Borrower role |
|---|---|---|---|---|---|
| A | 5,000,000 USD (cl. 2.1) OK | 5.20% (cl. 8.1) OK | 2030-06-30 (cl. 7.1) OK | Leverage max 3.0x (cl. 21.2) CHECK | Borrower (cl. 1) OK |
| B | 12,000,000 USD (cl. 2.1) OK | 6.10% (cl. 9.2) OK | 2031-03-31 (cl. 7.1) CHECK | Interest cover min 4.0x (cl. 22.1) CHECK | Borrower (cl. 1) OK |
| C | 8,000,000 USD (cl. 2.1) OK | MISSING | 2029-12-31 (cl. 6.1) OK | Leverage max 2.5x (cl. 20.3) CHECK | Borrower (cl. 1) OK |

Counts: 10 of 15 fields OK, 4 to check, 1 missing. A person reviews 5 fields instead of 15 (EXAMPLE data).

## Sign-off
End with: "Draft term table. A lawyer or credit officer checks every CHECK and MISSING field and signs off the table before it is used."

(c) 2026 Pavel Pravosud
