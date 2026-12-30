# SWYNEX Embedded Systems Internship – Task 1
## Define Interfaces

### Project summary
This project defines a file-based virtual sensor interface and validates the supplied fictional practice dataset. It does not connect to physical sensors.

### Files
- `practice-data.csv` – original supplied input (keep unchanged).
- `data-dictionary.csv` – supplied field descriptions.
- `validation-template.csv` – original blank validation template.
- `interface-spec.md` – virtual sensor interface, fields, units, rules and assumptions.
- `sensor_monitor.py` – Python validation and output program.
- `working-output.csv` – generated output.
- `validation-results.csv` – completed three-case validation table.
- `validation-run.txt` – observed test messages.

### Tools
- Python 3
- pandas
- numpy
- Any text editor / VS Code

Install dependencies:
```bash
python -m pip install pandas numpy
```

### Run
Keep the input CSV and Python file in the same folder, then run:
```bash
python sensor_monitor.py --input practice-data.csv --output working-output.csv
```

Expected normal-run message:
```text
SUCCESS: validated 24 records; wrote working-output.csv
```

### Workflow
1. Read the original `practice-data.csv` and `data-dictionary.csv`.
2. Preserve the original input and create a separate working output.
3. Validate required fields, timestamps, sensor names, statuses and numeric ranges.
4. Add the assumed unit and threshold comparison result.
5. Run normal, empty-input and invalid-sensor tests.
6. Record expected and observed outcomes in `validation-results.csv`.

### Assumptions
The supplied data dictionary does not specify physical units or sensor ranges. For this exercise only, the interface assumes voltage in V (0–100), current in A (0–100), and temperature in °C (-40–125). These are illustrative software-validation assumptions, not manufacturer or hardware specifications. `threshold_exceeded` is true only when value is greater than threshold.
### Output fields

The generated `working-output.csv` contains the six original input fields and two additional fields:

- `unit` – assigns the assumed measurement unit according to the sensor type.
- `threshold_exceeded` – returns `True` when the sensor value is greater than its threshold; otherwise, it returns `False`.

The program successfully processed all 24 practice records and generated an output containing 8 columns.

### Limitations
The dataset is simulated. No physical sensor, calibration, electrical measurement, network communication, real-time processing or safety control is implemented. The source `status` labels are preserved without assigning workflow meaning. Do not use these assumed units/ranges for real hardware without an approved sensor specification.

### Reproducibility and evidence
Run the command above. Compare the generated `working-output.csv` with the source. Review `validation-results.csv` and `validation-run.txt`. The validation evidence in this package is from the local tests performed on the supplied practice data and deliberately constructed synthetic test inputs.
