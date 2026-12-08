# AVEVA PI Web API practical exercise

In this project I built a Dashboard that shows simulated live data from equipments in two remote locations (Ottawa and Quebec) using the pi_client page.
This article from Shirajum M. guided me to create the emulator. The NuGreen db was adapted to canadian cities Ottawa and Quebec to get more confortable to read. To achieve this, since Aveva PI is a paid application, I used the solution described in the article described below, and the sample provided by AVEVA in their git repository.

## Files

| File | Purpose |
| --- | --- |
| `pi_client.py` | HTTP client used by the dashboard to call the emulator's PI Web API. |
| `dashboard.py` | Separate Flask application that gathers equipment and telemetry for the dashboard. Runs on port `5051` by default. |

## What is AVEVA PI

AVEVA PI System (formerly known as the OSIsoft PI System) is an industrial operations data management platform that collects, stores, contextualizes, and visualizes real-time and historical time-series data from equipment, sensors, and control systems. It is widely used in industries like oil and gas, utilities, manufacturing, and mining to monitor asset health, spot anomalies, and improve efficiency.

# AVEVA PI Simulator

The AVEVA Emulator is a lightweight AVEVA PI Web API & Asset Framework (AF) simulator built with Python, Flask, and SQLite. Instead of running a full AVEVA PI Server / AF environment locally, it mocks core PI Web API endpoints using an in-memory/code-defined NuGreen asset hierarchy (Ottawa and Quebec sites, Cracking Process area, boilers, compressors, and heat exchangers) and generates time-series telemetry every 15 seconds into a local SQLite database (pi_simulator.db).


## Reference Repository

| File | Purpose |
| --- | --- |
| `app.py` | PI Web API emulator. Serves the asset hierarchy, points, current values, recorded and interpolated streams, streamsets, and batch requests on port `5050`. |
| `hierarchy.py` | Defines the NuGreen asset hierarchy, sites, equipment, attributes, PI tags, paths, and WebIDs. The sites are Ottawa and Quebec. |
| `data_store.py` | Creates and queries `tag_data` in SQLite, generates simulated equipment values, and manages the background data generator. |
| `time_utils.py` | Parses PI-style relative times (such as `*-6h`) and intervals, and interpolates recorded values. |
| `pi_simulator.db` | SQLite database containing timestamped tag values and data-quality flags. |
| `templates/index.html` | Dashboard page. Lets you select equipment, view current attribute values, and see six-hour history charts. |
| `test_simulator.py` | Unit tests for the PI Web API emulator. |
| `requirements.txt` | Python package dependencies. |

## Setup and startup

Use two terminals from the project directory. On macOS/Linux, create and activate a virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

In the first terminal, start the PI Web API emulator:

```bash
python app.py
```

It initializes the SQLite table, clears and pre-populates approximately 24 hours of history if the database has fewer than 50,000 rows, and then generates new values every 15 seconds. The API listens on port `5050`.

In the second terminal, activate the same virtual environment and start the dashboard:

```bash
source .venv/bin/activate
python dashboard.py
```

Open <http://127.0.0.1:5051>. By default, the dashboard reads from `http://127.0.0.1:5050/piwebapi`. To use another emulator URL, set `PI_API_URL` when starting the dashboard, for example:

```bash
PI_API_URL=http://127.0.0.1:5050/piwebapi python dashboard.py
```

Stop either server with **Ctrl+C** in its terminal. Both Flask servers use development settings and should not be exposed as production services.

## Technical Details

- **Language**: Python 3.14.5
- **IDE**: PyCharm 
- **Operating System**: macOS  
- **Base Software**: Aveva PI (OSIsoft PI) System
- **Modules Used**:
  - `flask` – Framework to create local API server
  - `Requests`- To send HTTP requests
  - `sqlite3` – tstn
  - `unittest, sqlite3, os, json, math, random, threading, datetime, time, re, and urllib.parse` – Python's standard library

## References

AVEVA. (n.d.-a). AVEVA PI Web API: Getting started. AVEVA Documentation. https://docs.aveva.com/bundle/pi-web-api-reference/page/help/getting-started.html

AVEVA. (n.d.-b). Get interpolated values. AVEVA PI Web API Reference. https://docs.aveva.com/bundle/pi-web-api-reference/page/help/controllers/streamset/actions/getinterpolated.html

AVEVA. (n.d.-c). Get elements query. AVEVA PI Web API Reference. https://docs.aveva.com/bundle/pi-web-api-reference/page/help/controllers/element/actions/getelementsquery.html

AVEVA. (n.d.-d). AVEVA PI samples. GitHub. https://github.com/AVEVA/AVEVA-Samples-PI-System

Community User. (n.d.). NuGreen.xml. AVEVA Community. https://community.aveva.com/pi-square-community/f/pi-system-onboarding-hub/94730/nugreen-xml

Pallets Projects. (n.d.). Welcome to Flask. Flask documentation. https://flask.palletsprojects.com/

Python Software Foundation. (n.d.). os — Miscellaneous operating system interfaces. Python documentation. https://docs.python.org/3/library/os.html

Shirajum, M. (n.d.). AVEVA PI WebAPI emulator [Source code]. GitHub. https://github.com/mdshirajum/--Aveva_PI_WebAPI_Emulator/tree/main

Shirajum, M. (2026, June 11). AVEVA PI WebAPI emulator. LinkedIn. https://www.linkedin.com/pulse/aveva-pi-webapi-emulator-shirajum-munir-phd-ljbwc/


| Name                      | Disclaimer                                                          | License             |
| ------------------------- | --------------------------------------------------------------------- | ------------------- |
| [AVEVA PI Emulator](https://github.com/mdshirajum/--Aveva_PI_WebAPI_Emulator/tree/main)                    | License: Not specified in the provided README. The author describes the software as an independent, open-source development tool, but no specific open-source license is identified. | Not specified    |

---

*Developed as part of the 8279 Python Program – Academic Portfolio*