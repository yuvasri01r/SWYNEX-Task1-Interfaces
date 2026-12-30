# Virtual Sensor Interface Specification
**Project:** SWYNEX Embedded Systems Internship – Task 1: Define Interfaces  
**Project type:** Simulated sensor monitor  
**Version:** 1.0

## 1. Purpose
Define a consistent file-based interface for fictional sensor readings supplied in `practice-data.csv`. This is a software simulation only; it does not connect to physical sensors or production systems.

## 2. Input interface
The input is a UTF-8 CSV file with exactly these required fields:

| Field | Type / format | Meaning | Rule |
|---|---|---|---|
| `sample_id` | Text | Sample identifier | Required; preserve as text; non-empty |
| `timestamp` | ISO 8601 date/time text | Time of sample | Required; must be parseable; preserve source text |
| `sensor` | Text / enum | Sensor type | Required; allowed values: `voltage`, `current`, `temperature` |
| `value` | Numeric | Reading | Required; finite numeric value; unit depends on sensor |
| `threshold` | Numeric | Comparison threshold | Required; finite numeric value; same unit as `value` |
| `status` | Text / enum | Source status | Required; allowed values: `open`, `pending`, `closed`; preserved as supplied |

## 3. Virtual sensor types and units
The supplied data dictionary calls `value` and `threshold` fictional practice values and does not provide physical units. The following are **documented project assumptions**, not facts supplied by SWYNEX:

| Sensor | Assumed unit | Assumed acceptable range for `value` and `threshold` |
|---|---|---|
| `voltage` | volts (V) | 0 to 100 V |
| `current` | amperes (A) | 0 to 100 A |
| `temperature` | degrees Celsius (°C) | -40 to 125 °C |

A threshold must use the same unit and range as its sensor reading. These ranges are chosen for this simulated exercise and are not hardware specifications.

## 4. Output interface
The program creates `working-output.csv`. It retains all six source fields and adds:

- `unit`: assumed unit for the sensor type.
- `threshold_exceeded`: `true` when `value` is greater than `threshold`; otherwise `false`.

The supplied `status` field is not overwritten or reinterpreted. The comparison rule is a project assumption for demonstration and does not change the original status.

## 5. Error handling
- Missing required columns: reject the input and report the missing column names.
- Empty input (no data records): reject with a clear message.
- Unknown sensor, unknown status, non-numeric/non-finite values, invalid timestamps, or values outside the documented range: reject the input and identify the row and field.
- Do not silently replace missing or invalid values.

## 6. Assumptions and limitations
1. All input data is fictional practice data.
2. Units and ranges above are assumptions because the supplied data dictionary does not define them.
3. `threshold_exceeded` uses the rule `value > threshold`; equality is not considered exceeded.
4. `status` is treated as a source label only; its workflow meaning is not defined in the supplied files.
5. No physical sensor, calibration, sampling hardware, network interface, or real-time guarantee is implemented.
6. This interface is for the supplied simulated dataset only and must be reviewed before use with real hardware.
