# WeatherBench

WeatherBench turns a station export into daily summaries. It reads timestamped CSV observations, reports malformed rows, and calculates temperature, humidity and rainfall statistics without uploading the source data.

![Workflow](assets/flow.svg)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![CSV](https://img.shields.io/badge/Input-CSV-0F766E) ![License](https://img.shields.io/badge/License-MIT-green)

## Expected CSV

The header must contain `timestamp,temp_c,humidity_pct,rain_mm`. Timestamps use ISO 8601, for example `2026-12-01T09:30:00+00:00`.

```csv
timestamp,temp_c,humidity_pct,rain_mm
2026-12-01T09:00:00Z,8.2,71,0.0
2026-12-01T12:00:00Z,11.4,64,0.2
```

## Run

```bash
python3 main.py station.csv
python3 main.py station.csv --json
```

## Features
- Daily minimum, maximum and mean temperature.
- Daily mean relative humidity and total recorded rainfall.
- Invalid-row reporting with source line numbers.
- JSON output for charts or downstream analysis.
- No network calls and no third-party packages.

WeatherBench summarizes the values in the file; it does not forecast weather or validate the accuracy of a sensor.

## Requirements and tests

Python 3.10+. Run tests with `python3 -m unittest discover -s tests -v`.

## Layout

```text
main.py
tests/test_main.py
assets/flow.svg
.github/workflows/test.yml
```

## Contributing

Include a small anonymized CSV sample and expected daily result with bug reports.

## License

MIT.
