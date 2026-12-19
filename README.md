# Statistical Analysis of Temperature and Humidity Variations Using ESP32 Sensor Data

## 1. Project Overview

This project analyses temperature and humidity data using Python in a Linux environment. It demonstrates how sensor data can be processed, cleaned, statistically analysed, and visualised.

A simulated sample dataset is used for software development and testing. It represents the type of data that could be collected from an ESP32 sensor.

## 2. Objectives

- Organise project files using Linux directories.
- Load and process CSV data using Python.
- Calculate statistical measures such as mean, median, variance, and standard deviation.
- Analyse the correlation between temperature and humidity.
- Generate graphs to visualise variations over time.
- Store processed data, reports, and execution logs.

## 3. Technologies Used

- Operating System: Ubuntu Linux (WSL)
- Programming Language: Python
- Libraries: Pandas, NumPy, Matplotlib, Seaborn
- Testing: Pytest
- Data Format: CSV
- Code Editor: Nano

## 4. Project Structure

```text
statistcal_analysis_temp/
├── README.md
├── docs/
├── data/
│   ├── input/
│   └── processed/
├── src/
│   ├── main.py
│   └── modules/
├── scripts/
├── config/
├── logs/
├── tests/
└── results/
    ├── output/
    └── reports/
```

## 5. Project Workflow

1. Load the temperature and humidity dataset.
2. Clean the dataset by removing missing values.
3. Calculate statistical measurements.
4. Calculate the correlation between temperature and humidity.
5. Generate temperature and humidity graphs.
6. Save processed data and the analysis report.
7. Record execution information in the log file.

## 6. How to Run the Project

Navigate to the project directory:

```bash
cd ~/statistcal_analysis_temp
```

Run the project:

```bash
./scripts/run.sh
```

## 7. Output Files

- `cleaned_data.csv` – cleaned dataset.
- `temperature_graph.png` – temperature variation graph.
- `humidity_graph.png` – humidity variation graph.
- `analysis_report.txt` – statistical analysis report.
- `execution.log` – project execution log.

## 8. Conclusion

This project demonstrates the use of Linux commands, Python programming, data processing, statistical analysis, and data visualisation in a structured software project. The simulated dataset allows the software workflow to be tested before connecting actual ESP32 sensor data.
