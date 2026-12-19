"""Domestic flight service reliability. Author: Chitrang."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
raw_fields = {
    "FlightDate":"Scheduled service date", "Origin":"Departure airport code",
    "Reporting_Airline":"Reporting carrier code", "ArrDel15":"Arrival delay at least 15 minutes, otherwise 0; absent for cancellations and diversions",
    "ArrDelayMinutes":"Nonnegative arrival delay minutes, early arrivals set to zero; missing for cancellations and diversions",
    "Cancelled":"Cancellation indicator", "Diverted":"Diversion indicator",
}
fields = {
    "Service":"Date, reporting carrier and departure airport key",
    "Date":"Scheduled service date", "Carrier":"Reporting carrier code", "Origin":"Departure airport code",
    "Scheduled":"Number of scheduled flights in this group",
    "Completed":"Arrivals with a reported on-time outcome, excluding cancelled and diverted services",
    "Punctual":"Completed flights arriving less than 15 minutes late",
    "Delayed":"Completed flights arriving at least 15 minutes late",
    "Cancellations":"Cancelled schedules", "Diversions":"Diverted schedules",
    "Minutes":"Total nonnegative delay minutes across completed flights, including short delays",
    "Day":"Scheduled weekday, Monday first",
}


def prepare():
    raw = pd.read_csv(ROOT / "data/raw/schedules.csv.gz")
    assert raw.FlightDate.between("2024-01-01","2024-01-31").all()
    assert raw[["Cancelled","Diverted"]].isin([0,1]).all().all()
    complete = (raw.Cancelled + raw.Diverted).eq(0)
    assert complete.equals(raw.ArrDel15.notna()) and complete.equals(raw.ArrDelayMinutes.notna())
    assert raw.ArrDelayMinutes[complete].ge(15).eq(raw.ArrDel15[complete]).all()
    data = raw.groupby(["FlightDate","Reporting_Airline","Origin"], as_index=False).agg(
        Scheduled=("Origin","size"), Completed=("ArrDel15","count"),
        Delayed=("ArrDel15","sum"), Cancellations=("Cancelled","sum"),
        Diversions=("Diverted","sum"), Minutes=("ArrDelayMinutes","sum"))
    data = data.rename(columns={"FlightDate":"Date","Reporting_Airline":"Carrier"})
    data["Punctual"] = data.Completed - data.Delayed
    data["Service"] = data.Date+"-"+data.Carrier+"-"+data.Origin
    data["Day"] = pd.to_datetime(data.Date).dt.strftime("%u %a")
    for c in ["Delayed","Cancellations","Diversions","Minutes","Punctual"]:
        data[c] = data[c].astype("int64")
    assert data.Scheduled.sum() == len(raw) and data.Service.is_unique
    assert data.Scheduled.eq(data.Punctual + data.Delayed + data.Cancellations + data.Diversions).all()
    assert data.Minutes.sum() == raw.ArrDelayMinutes.sum()
    return raw, data[list(fields)]


def findings(data):
    days = data.groupby("Date")[["Scheduled","Cancellations","Punctual","Completed"]].sum()
    rates = days.Cancellations / days.Scheduled
    by_origin = data.groupby("Origin").Minutes.sum().nlargest(5)
    return [
        f"{data.Punctual.sum():,} of {data.Completed.sum():,} measured arrivals were on time ({data.Punctual.sum()/data.Completed.sum():.2%}).",
        f"{data.Scheduled.sum():,} scheduled services included {data.Cancellations.sum():,} cancellations and {data.Diversions.sum():,} diversions. Neither counts as an on-time arrival.",
        f"The highest cancellation rate was {rates.max():.2%} on {rates.idxmax()}, versus {data.Cancellations.sum()/data.Scheduled.sum():.2%} for the month.",
        f"Flights from {', '.join(by_origin.index)} accounted for {by_origin.sum()/data.Minutes.sum():.1%} of arrival delay minutes. Larger airports handle more flights.",
    ]


if __name__ == "__main__":
    source, clean = prepare()
    clean.to_csv(ROOT / "data/clean/records.csv", index=False)
    print(*findings(clean), sep="\n")
