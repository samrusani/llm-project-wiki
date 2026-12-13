# Monthly reconciliation

This is a fictional product decision for the order reporting demo.

On 2026-03-10 the reporting team chose to freeze the rows for both the downloadable spreadsheet and the printable statement at the last completed refresh.

The finance team compares the two reports during reconciliation. For the same refresh, both reports must contain the same orders even if a new order arrives between downloads. The team considered reading the latest orders for each download, but that could give the two reports different totals.

The order screen may show a new order immediately. Support uses “spreadsheet” for CSV and “statement” for PDF.

The decision sets no maximum refresh interval.
