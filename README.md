# Schema Drift Monitor

A hotel release changed check-in time, dropped the city and removed a spa entity. The markup still parses. Comparing snapshots makes each change reviewable.

Run `python3 drift.py` (Python 3.9+, no dependencies).

```text
removed /#hotel/address/addressLocality "Miami" -> null
changed /#hotel/checkinTime "16:00" -> "15:00"
removed /#spa {"@id": "#spa", "@type": "DaySpa", "name": "Cedar Spa"} -> null
3 differences
```

## Release workflow

1. Save the approved and candidate JSON-LD for the same URL as two JSON files. Use one object, a list of objects or an @graph array. Keep stable, unique top-level @id values.
2. Run `python3 drift.py approved.json candidate.json`. The exit code is 1 when differences are found. Check stderr for input errors before treating an unsuccessful run as drift.
3. Confirm business facts against the rendered page and the property team. Check removed entities against intended template changes. Retest corrected output before replacing the baseline.
4. For supported search features, run the [Rich Results Test](https://search.google.com/test/rich-results) separately.

Object key order and top-level entity order are ignored. Arrays inside properties are compared as complete ordered values. A changed ID appears as a removal plus an addition. Context expansion, redirects and semantic equivalence are outside this structural comparison. A change requires review and may be intentional.

---
[Patricia Perez](https://github.com/pperezalves) · International SEO & AI Search
