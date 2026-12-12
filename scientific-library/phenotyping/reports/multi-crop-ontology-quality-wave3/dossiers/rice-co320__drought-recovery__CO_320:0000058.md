# Dossier — drought-recovery ↔ CO_320:0000058

Packet: `packets/rice-co320__drought-recovery__CO_320:0000058.md` · algorithmic verdict: `candidate_equivalent_pending_review` · drift: none
**Research recommendation: candidate_equivalent_pending_review (retained, conditional)** (not approval; reviewer fields remain empty)

## Analysis (source-verified facts first)
CO method CO_320:0000404: estimate % plants recovering 10 days after soaking ends drought, with prior stress degree indicated; CO scale categories 1=90-100% ... 9=0-19% (inverse direction, best=1). Pack: rate recovered plants 10 days after watering, SES ordinal 1,3,5,7,9 with grade meanings 'require the source table'. Timing, denominator (exposed population) and % basis align; equivalence hinges on pack SES grade table matching CO bands/direction.

## CO variables inspected
- `CO_320:0000715` DhtRecov_Est_0to9 · CO_320:0000404 Drought recovery estimation · scale CO_320:0000405 drought recovery scale (Ordinal) stage=—

## Pack chain
- Trait: Fraction of drought-damaged rice plants recovering after water becomes available.
- Method: Rice drought recovery measurement
- Scale: ordinal unit=None

## Reviewer questions
- Does pack SES source table use identical % bands and direction (1=best)?
- Is prior drought severity recorded comparably in both protocols?

## Decision
- Decision: ______ (empty)
- Reviewer: ______ (empty)

## Retrieval annex (Wave 3 follow-up, primary source inspected)
IRRI SES 5th ed. (PDF sha256 1c5889a7…82002) printed p.37, Recovery (DRR): scores taken 10 days after soaking rain/watering, prior stress degree indicated; scale (plants recovered) 1=90-100%, 3=70-89%, 5=40-69%, 7=20-39%, 9=0-19%. CO scale CO_320:0000405 categories are **identical bands and direction**, and CO method CO_320:0000404 specifies the same 10-day timing and prior-stress indication.
**Updated research recommendation:** candidate_equivalent_pending_review (strengthened; grade-table blocker resolved). Remaining reviewer items: confirm exposed-population denominator and drought-imposition protocol comparability. Not approved.
