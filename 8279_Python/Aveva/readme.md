# AVEVA PI Emulator

This project is a lightweight AVEVA PI Web API & Asset Framework (AF) simulator built with Python, Flask, and SQLite. Instead of running a full AVEVA PI Server / AF environment locally, it mocks core PI Web API endpoints using an in-memory/code-defined NuGreen asset hierarchy (Ottawa and Quebec sites, Cracking Process area, boilers, compressors, and heat exchangers) and generates time-series telemetry every 15 seconds into a local SQLite database (pi_simulator.db).

# Main reference

This article from Shirajum M. guided me to create the emulator. The NuGreen db was adapted to canadian cities Ottawa and Quebec to get more confortable to read.
article: https://www.linkedin.com/pulse/aveva-pi-webapi-emulator-shirajum-munir-phd-ljbwc/
repo: https://github.com/mdshirajum/--Aveva_PI_WebAPI_Emulator/tree/main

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

## My Python exercise

| File | Purpose |
| --- | --- |
| `pi_client.py` | HTTP client used by the dashboard to call the emulator's PI Web API. |
| `dashboard.py` | Separate Flask application that gathers equipment and telemetry for the dashboard. Runs on port `5051` by default. |

## City names and dashboard page

For this Python exercise, the core city names were modified from the original US cities. The site names (Ottawa and Quebec) are reflected in the site hierarchy, paths, WebIDs, and PI tag names in `hierarchy.py`; `data_store.py` uses matching prefixes for generated tags, and the database stores history under those tag names.
And the dashboard was built 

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

## Checking the setup

The PI API root is <http://127.0.0.1:5050/piwebapi>. To confirm the city names returned by the emulator:

```bash
curl http://127.0.0.1:5050/piwebapi/databases/db_nugreen/elements
```

The response should include Ottawa and Quebec. Run the simulator tests with:

```bash
python -m unittest -v test_simulator.py
```

References:

https://docs.aveva.com/bundle/pi-web-api-reference/page/help/getting-started.html

https://docs.aveva.com/bundle/pi-web-api-reference/page/help/controllers/streamset/actions/getinterpolated.html

https://docs.aveva.com/bundle/pi-web-api-reference/page/help/controllers/element/actions/getelementsquery.html

https://github.com/AVEVA/AVEVA-Samples-PI-System

https://community.aveva.com/pi-square-community/f/pi-system-onboarding-hub/94730/nugreen-xml

https://flask.palletsprojects.com/

https://docs.python.org/3/library/os.html

