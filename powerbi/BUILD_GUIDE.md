# US flight reliability | Power BI Desktop

Author: Chitrang

Open [the saved report](Published/Flights.pbix) to explore without refreshing. SHA-256: `7b555999a03c34d10188ec0506a001d60a94b38e06c81741316a4dd4ab2bf9c1`.

## Rebuild

Open [the editable project](Published/Flights.pbip). On a different machine change File.Contents in the TMDL partitions or Power Query to the local `Published/csv` folder before refreshing. Import Activity and each Axis CSV. Use the data types in Published/Flights.SemanticModel/definition/tables. Create single-direction one-to-many relationships as follows:

- `Axis1[Date]` → `Activity[Date]`
- `Axis2[Carrier]` → `Activity[Carrier]`
- `Axis3[Origin]` → `Activity[Origin]`
- `Axis4[Day]` → `Activity[Day]`

An optional daily calendar is supplied in csv/calendar.csv. Replace the Date axis with this calendar for daily time intelligence, and mark Date as the date column. The saved model filters on observed dates.

Use [the measure definitions](measures.dax) and [palette](theme.json). Source facts are in `csv/fact.csv`; do not load both fact copies.

## Pages

All pages have dropdowns for Date, Carrier, Origin and a title and footer. Filters are page-local. Native chart tooltips show the dimension and measure. Select a mark to cross-filter or use the eraser to clear a slicer. Standard page tabs provide navigation; no bookmark is required. For a reset bookmark, clear all selections and capture the Data state on each page.

- Executive Summary: cards for On-time rate, Flights scheduled, Cancellation rate, Mean delay minutes; column chart of On-time rate by Date; horizontal bars of Flights scheduled by Carrier.
- Deep Dive: bars of Cancellation rate by Origin; columns of Mean delay minutes by Date; table by Carrier and Origin with On-time rate, Flights scheduled, Cancellation rate, Mean delay minutes, On-time arrivals, Measured arrivals.
- Details: sortable Activity table with Service, Date, Carrier, Origin, Scheduled, Completed, Punctual, Delayed, Cancellations, Diversions.

## Verification

After refresh and again after reopening the saved PBIX, compare [these DAX queries](Published/checks.json) with the expected values. Each row returns the measures in file order, starting at m0. 60 comparisons per run. All three page views were checked after reopening.
