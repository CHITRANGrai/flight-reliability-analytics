# Data dictionary

January 2024 · 547,271 source rows in the extract · 42,915 service groups after preparation.

Use every January 2024 flight in the domestic reporting extract. Group by service date, reporting carrier and departure airport. The on-time rate divides arrivals less than 15 minutes late by measured arrivals. Cancellations divide by scheduled flights. Mean delay uses all measured arrivals, including early flights at zero minutes. A missing arrival outcome is never scored as on time. Dashboard comparisons use the last two dates in the selection. Carrier codes refer to reporting airlines, not necessarily the marketing brand.

## Raw Data

- **FlightDate** (str, 0 missing): Scheduled service date
- **Reporting_Airline** (str, 0 missing): Reporting carrier code
- **Origin** (str, 0 missing): Departure airport code
- **ArrDelayMinutes** (float64, 21,901 missing): Nonnegative arrival delay minutes, early arrivals set to zero; missing for cancellations and diversions
- **ArrDel15** (float64, 21,901 missing): Arrival delay at least 15 minutes, otherwise 0; absent for cancellations and diversions
- **Cancelled** (float64, 0 missing): Cancellation indicator
- **Diverted** (float64, 0 missing): Diversion indicator

## Cleaned Data

- **Service** (str, 0 missing): Date, reporting carrier and departure airport key
- **Date** (str, 0 missing): Scheduled service date
- **Carrier** (str, 0 missing): Reporting carrier code
- **Origin** (str, 0 missing): Departure airport code
- **Scheduled** (int64, 0 missing): Number of scheduled flights in this group
- **Completed** (int64, 0 missing): Arrivals with a reported on-time outcome, excluding cancelled and diverted services
- **Punctual** (int64, 0 missing): Completed flights arriving less than 15 minutes late
- **Delayed** (int64, 0 missing): Completed flights arriving at least 15 minutes late
- **Cancellations** (int64, 0 missing): Cancelled schedules
- **Diversions** (int64, 0 missing): Diverted schedules
- **Minutes** (int64, 0 missing): Total nonnegative delay minutes across completed flights, including short delays
- **Day** (str, 0 missing): Scheduled weekday, Monday first
