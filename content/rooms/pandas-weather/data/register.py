# The instrument cabinet: the station's instrument register, exported from its database. Loaded before your code runs.
# register_json: the export as JSON text, exactly as the file holds it.
register_json = '''{
 "station": {
  "id": "HFN",
  "name": "Hochfirn",
  "elevation_m": 3106
 },
 "exported": "2025-11-14T08:12:00Z",
 "instruments": [
  {
   "serial": "TH-0912",
   "kind": "thermometer",
   "model": {
    "maker": "Lambrecht",
    "type": "Pt100"
   },
   "mount": {
    "place": "screen",
    "height_m": 2
   },
   "history": [
    {
     "date": "2021-06-02",
     "event": "installed"
    },
    {
     "date": "2024-06-11",
     "event": "calibrated",
     "factor": 1.0
    },
    {
     "date": "2025-06-17",
     "event": "calibrated",
     "factor": 1.0
    }
   ]
  },
  {
   "serial": "WS-4471",
   "kind": "anemometer",
   "model": {
    "maker": "Theodor Friedrichs",
    "type": "cup"
   },
   "mount": {
    "place": "north mast",
    "height_m": 10
   },
   "history": [
    {
     "date": "2019-07-02",
     "event": "installed"
    },
    {
     "date": "2023-06-14",
     "event": "calibrated",
     "factor": 0.987
    },
    {
     "date": "2024-06-20",
     "event": "calibrated",
     "factor": 0.981
    },
    {
     "date": "2025-09-03",
     "event": "removed",
     "note": "bearing worn"
    }
   ]
  },
  {
   "serial": "WS-3388",
   "kind": "anemometer",
   "model": {
    "maker": "Theodor Friedrichs",
    "type": "cup"
   },
   "mount": {
    "place": "roof",
    "height_m": 2
   },
   "history": [
    {
     "date": "2021-05-27",
     "event": "installed"
    },
    {
     "date": "2024-06-20",
     "event": "calibrated",
     "factor": 1.019
    },
    {
     "date": "2025-06-03",
     "event": "calibrated",
     "factor": 1.012
    }
   ]
  },
  {
   "serial": "WS-5203",
   "kind": "anemometer",
   "model": {
    "maker": "Theodor Friedrichs",
    "type": "cup, heated"
   },
   "mount": {
    "place": "north mast",
    "height_m": 10
   },
   "history": [
    {
     "date": "2025-08-21",
     "event": "calibrated",
     "factor": 0.962
    },
    {
     "date": "2025-09-03",
     "event": "installed"
    },
    {
     "date": "2025-11-06",
     "event": "calibrated",
     "factor": 0.948
    }
   ]
  },
  {
   "serial": "WS-2950",
   "kind": "anemometer",
   "model": {
    "maker": "Thies",
    "type": "ultrasonic"
   },
   "mount": {
    "place": "north mast",
    "height_m": 6
   },
   "history": [
    {
     "date": "2022-09-14",
     "event": "installed"
    },
    {
     "date": "2025-05-08",
     "event": "calibrated",
     "factor": 1.004
    }
   ]
  },
  {
   "serial": "RG-0388",
   "kind": "rain gauge",
   "model": {
    "maker": "Hellmann",
    "type": "heated"
   },
   "mount": {
    "place": "platform",
    "height_m": 1
   },
   "history": [
    {
     "date": "2018-07-11",
     "event": "installed"
    },
    {
     "date": "2025-07-01",
     "event": "calibrated",
     "factor": 1.03
    }
   ]
  },
  {
   "serial": "SD-1170",
   "kind": "snow depth",
   "model": {
    "maker": "Sommer",
    "type": "ultrasonic"
   },
   "mount": {
    "place": "platform",
    "height_m": 3
   },
   "history": [
    {
     "date": "2020-10-05",
     "event": "installed"
    },
    {
     "date": "2025-09-29",
     "event": "calibrated",
     "factor": 0.995
    }
   ]
  }
 ]
}'''


def _is_num(v):
    from numbers import Real
    return isinstance(v, Real) and not isinstance(v, bool) and v == v


def _verdict(problems):
    for p in problems:
        print(p)
    return "approved" if not problems else "rejected"


def _utc(v):
    """A single time as a UTC Timestamp (naive times count as UTC), or None."""
    import pandas as _pd
    try:
        t = _pd.Timestamp(v)
    except Exception:
        return None
    if t is _pd.NaT or t != t:
        return None
    return t.tz_localize("UTC") if t.tzinfo is None else t.tz_convert("UTC")


def _register_check(flat, serial, factor):
    """The register: one row per history event, the anemometer that measured the storm, and its factor on the night."""
    import pandas as _pd
    problems = []
    if not isinstance(flat, _pd.DataFrame):
        problems.append("flat should be a DataFrame with one row per event in the instruments' histories. / flat soll ein DataFrame mit einer Zeile pro Ereignis in den Verläufen der Instrumente sein.")
    elif len(flat) == 7:
        problems.append("flat has one row per instrument. Each instrument's history is a list: give every event its own row. / flat hat eine Zeile pro Instrument. Der Verlauf jedes Instruments ist eine Liste: Gebt jedem Ereignis eine eigene Zeile.")
    elif len(flat) != 19:
        problems.append("flat should have one row per event in the instruments' histories. / flat soll eine Zeile pro Ereignis in den Verläufen der Instrumente haben.")
    elif not any(str(c).endswith("serial") for c in flat.columns):
        problems.append("flat should keep each event's instrument: a column with the serial number. / flat soll das Instrument jedes Ereignisses behalten: eine Spalte mit der Seriennummer.")
    s = str(serial).strip().upper() if isinstance(serial, str) else None
    if s is None:
        problems.append("serial should be a serial number (a string). / serial soll eine Seriennummer sein (ein String).")
    elif s == "WS-4471":
        problems.append("serial: WS-4471 was on the mast for years, but was it there in the storm night? / serial: WS-4471 war jahrelang am Mast, aber war es in der Sturmnacht dort?")
    elif s in ("WS-3388", "WS-2950"):
        problems.append(f"serial: {s} measured the storm too, but it isn't the anemometer the mast computer reads. / serial: {s} hat den Sturm auch gemessen, ist aber nicht das Anemometer, das der Mastrechner ausliest.")
    elif s != "WS-5203":
        problems.append("serial is off: which anemometer measured the storm for the mast computer? / serial stimmt nicht: Welches Anemometer hat den Sturm für den Mastrechner gemessen?")
    if not _is_num(factor):
        problems.append("factor must be a number. / factor muss eine Zahl sein.")
    elif abs(factor - 0.948) < 1e-9:
        problems.append("factor comes from a calibration after the storm. Which calibration was in force on 26 October? / factor stammt von einer Kalibrierung nach dem Sturm. Welche Kalibrierung galt am 26. Oktober?")
    elif abs(factor - 0.962) > 1e-9:
        problems.append("factor is off: the correction factor of that anemometer in the storm night. / factor stimmt nicht: der Korrekturfaktor dieses Anemometers in der Sturmnacht.")
    return _verdict(problems)
