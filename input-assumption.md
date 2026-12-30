# Input Assumptions – SWYNEX Task 1

## Dataset Information
- Input file: practice-data.csv
- Total records: 24
- Total fields: 6
- Dataset type: Fictional practice data

## Sensor Types
1. Voltage
2. Current
3. Temperature

## Field Assumptions
- sample_id: Unique text identifier.
- timestamp: ISO 8601 date/time.
- sensor: Virtual sensor name.
- value: Numeric sensor reading.
- threshold: Numeric comparison threshold.
- status: Source status label.

## Important Decisions
- Original input data will not be modified.
- Missing values will not be silently replaced.
- Sensor units must be explicitly documented.
- Any additional test data will be labelled synthetic.
- The project will be implemented as a software simulation.