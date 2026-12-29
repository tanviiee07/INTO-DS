# Society Energy Data Analysis

This project analyzes fictional electricity consumption data for ten residential flats. It generates daily meter readings and summarizes them into monthly electricity usage reports. The project demonstrates a professional data analysis folder structure using Python and Git.

## Dataset

The data is fictional and generated using Python with random seed 42.

- Flats: A101 to A110
- Period: January to March 2026
- Total daily records: 900
- Raw columns: date, flat_id, units_kwh
- Processed columns: flat_id, month, total_kwh, avg_daily_kwh

## Setup Instructions

Python 3 is required.

Run these commands in order:

1. Generate raw data:

   python scripts/generate_raw.py

2. Generate monthly summaries:

   python scripts/clean_readings.py

3. Open:

   data/processed/readings_monthly.csv

The raw dataset is excluded from Git and must be regenerated after cloning.

## Top 3 Flats by Total Electricity Usage