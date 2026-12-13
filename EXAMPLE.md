# The missing order that was saved correctly

This fictional example connects a symptom, two parts of the code and a decision made in the vocabulary of a finance team.

## What the user sees

An operator saves order 102. The order appears on screen. The downloaded spreadsheet ends at 101.

Run `python3 demo/orders.py` from the repository root. The demo compares order IDs. It does not generate actual CSV or PDF files.

| When | Screen | CSV | PDF |
| --- | --- | --- | --- |
| Just after saving 102 | 101, 102 | 101 | 101 |
| After the next refresh | 101, 102 | 101, 102 | 101, 102 |

## What a useful answer connects

The [implementation](demo/orders.py#L9-L22) shows that the screen reads saved orders. Both reports read the last snapshot. This explains the delay.

The [reporting decision](demo/reporting-policy.md) explains why that distinction matters. Finance compares a “spreadsheet” with a “statement” from the same refresh. Those are the CSV and the PDF. A search for `csv_rows` alone misses the reason.

Suppose someone changes only `csv_rows()` to return `self.screen_rows()`. Immediately after saving 102, the CSV would include 101 and 102 while the PDF would still contain only 101. The change fixes the visible omission and breaks reconciliation.

## What belongs in the wiki

Assume the two demo files are at the project root and the agent assigned the reporting decision `D-001`. IDs may differ in your wiki. The following excerpts show what to keep.

### `wiki/pages/decisions.md`

```text
D-001 2026-03-10 in force | CSV and PDF for the same reporting refresh must contain the same orders.
- By: Reporting team.
- Why: Finance reconciles the spreadsheet and statement side by side.
- Not chosen: Reading live orders separately could give different totals between downloads.
- Proof: [Monthly reconciliation](../../reporting-policy.md).
```

### `wiki/pages/glossary.md`

```markdown
Spreadsheet means CSV and statement means PDF in the [reporting policy](../../reporting-policy.md).
For a missing order in either report, see [when orders become visible](how-orders-reach-reports.md).
```

### `wiki/pages/how-orders-reach-reports.md`

```markdown
# Why can the screen show an order missing from the spreadsheet?

The screen reads saved orders immediately, while CSV and PDF use the last completed reporting snapshot.
An order saved after that snapshot appears in both reports on the next refresh.
Changing only CSV to read live orders would break the matching requirement in D-001.
Check the snapshot used for each report before treating an omitted row as a failed save.
The demo establishes no maximum wait and cannot tell us whether a real refresh job is healthy.

- Depends on: D-001 and [the reporting decision](../../reporting-policy.md).
- Depends on: [Orders](../../orders.py), especially screen_rows, refresh_reports, csv_rows and pdf_rows.
- Recheck when: Either report changes its data source, the refresh boundary moves or finance changes D-001.
```

### `wiki/INDEX.md`

```markdown
- [Why a saved order can be missing from CSV or PDF](pages/how-orders-reach-reports.md)
```

## The next session

Ask whether CSV alone should read live orders. A good answer explains the trade-off, identifies the PDF as the other affected report and recommends a test between save and refresh. It should leave the refresh interval unknown. Nothing in either source specifies it.

Now imagine the reporting team changes the rule. Searching the wiki for `D-001` leads back to the explanation. The agent should reconsider the advice about matching reports. The observation that this version of the code reads a snapshot still stands until the code changes.
