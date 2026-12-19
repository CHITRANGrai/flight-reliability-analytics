# US flight reliability

Author: Chitrang

[Interactive dashboard](https://flight-reliability-analytics.vercel.app) · [Excel workbook](https://github.com/CHITRANGrai/flight-reliability-analytics/raw/refs/heads/main/excel/flight-reliability-analytics.xlsx) · [Power BI report](https://github.com/CHITRANGrai/flight-reliability-analytics/raw/refs/heads/main/powerbi/Published/Flights.pbix) · [Executed notebook](notebooks/analysis.ipynb)

## Decision

When did scheduled service deteriorate, and where should an operations team investigate high volumes of disruption?

![Overview](docs/screenshots/overview.png)

## Key insights

- 398,960 of 525,370 measured arrivals were on time (75.94%).
- 547,271 scheduled services included 20,389 cancellations and 1,512 diversions. Neither counts as an on-time arrival.
- The highest cancellation rate was 15.91% on 2024-01-15, versus 3.73% for the month.
- Flights from DFW, ORD, DEN, ATL, CLT accounted for 21.4% of arrival delay minutes. Larger airports handle more flights.

## Business impact

Review rebooking capacity on the highest cancellation days and examine turnaround processes at origins contributing the most delay minutes. Compare airports of similar volume and route mix before allocating staff. One winter month cannot establish persistent performance or the cause of delays.

## Methodology

January 2024. The [source extract](data/raw/schedules.csv.gz) has 547,271 rows. The [analysis file](data/clean/records.csv) contains 42,915 service groups. Use every January 2024 flight in the domestic reporting extract. Group by service date, reporting carrier and departure airport. The on-time rate divides arrivals less than 15 minutes late by measured arrivals. Cancellations divide by scheduled flights. Mean delay uses all measured arrivals, including early flights at zero minutes. A missing arrival outcome is never scored as on time. Dashboard comparisons use the last two dates in the selection. Carrier codes refer to reporting airlines, not necessarily the marketing brand.

[Data dictionary](docs/data_dictionary.md) · [Breakdown](docs/screenshots/breakdown.png) · [Record browser](docs/screenshots/records.png) · [Mobile layout](docs/screenshots/mobile.png)

## Working with the files

- Excel: change the gold selector on Dashboard. Microsoft Excel recalculated the workbook and all four figures matched independent calculations for every dropdown selection. The source table supports adding pivot tables and slicers manually.
- Power BI Desktop: open the PBIX with embedded data. All three pages and 12 measures were tested after reopening. [Editable source](powerbi/Published/Flights.pbip) · [Rebuild and verification](powerbi/BUILD_GUIDE.md).
- Web: choose a segment or select a chart mark. Use Records to sort, search and export the selection. The key insights describe the full sample. Built with Apache ECharts and JavaScript. The included dashboard and workbook are snapshots.

## Reproduce the analysis

From the repository root, use Python 3.12 and pandas. The preparation script writes the clean CSV. Run the notebook with a Python kernel to review the calculations. Serve the dashboard locally:

```bash
python -m pip install -r requirements.txt
python src/prepare.py
python -m http.server 8800 --directory dashboard
```

Open http://localhost:8800. For browser checks and screenshots run `python -m playwright install chromium` and `python docs/capture.py`.

Data source: Reporting Carrier On-Time Performance, US Bureau of Transportation Statistics, January 2024, https://transtats.bts.gov/PREZIP/On_Time_Reporting_Carrier_On_Time_Performance_1987_present_2024_1.zip (public US federal statistics; selected fields).
