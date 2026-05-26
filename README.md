# FastBox Delivery System

## Overview

This project simulates a one-day delivery operation for a fictional logistics company called FastBox.

The system:
- Reads delivery data from JSON files
- Assigns packages to nearest delivery agents
- Simulates deliveries
- Calculates travel distance and efficiency
- Generates reports in JSON and CSV formats

---

## Features

- Dynamic JSON parsing
- Supports multiple JSON schemas
- Euclidean distance calculation
- Nearest-agent package assignment
- Agent position updates after delivery
- Delivery performance report
- CSV export
- Exception handling
- Multiple test case support

---

## Project Structure

FastBox-Delivery-System/
│
├── data/
├── output/
├── main.py
├── utils.py
├── README.md
├── requirements.txt
└── .gitignore

---

## Assumptions

1. Agent position updates after each delivery.
2. If two agents are equally near, alphabetical tie-breaking is used.
3. Distances are rounded to 2 decimal places.
4. Invalid warehouse references are skipped safely.
5. Multiple JSON schemas are supported.

---

## Distance Formula

Euclidean distance formula is used:

d = √((x2 - x1)^2 + (y2 - y1)^2)

---

## How to Run

### Activate virtual environment

Windows:

venv\Scripts\activate

### Run program

python main.py data/test_case_1.json

---

## Output

Generated files:
- output/report.json
- output/top_agent.csv

---

## Technologies Used

- Python
- JSON
- CSV
- Math Module

---

## Bonus Features

- CSV export
- Dynamic routing simulation
- Flexible schema handling