
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Page formatting
section = doc.sections[0]
section.top_margin = Inches(0.8)
section.bottom_margin = Inches(0.8)

# Title
title = doc.add_heading(
    "Statistical Analysis of Temperature and Humidity Variations",
    0
)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_paragraph(
    "Using ESP32 Sensor Data"
)
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Project Documentation",
    style="Subtitle"
).alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_heading("1. Introduction", level=1)
doc.add_paragraph(
    "This project focuses on processing and analysing temperature "
    "and humidity data using Python in a Linux environment. It demonstrates "
    "how environmental data can be organised, cleaned, statistically "
    "analysed and visualised."
)

doc.add_heading("2. Project Objectives", level=1)
objectives = [
    "Organise project files using a structured Linux directory system.",
    "Load temperature and humidity data from a CSV file.",
    "Clean the dataset by handling missing values.",
    "Calculate statistical measurements.",
    "Analyse the relationship between temperature and humidity.",
    "Generate graphs and save analysis reports.",
    "Maintain execution logs and perform software testing."
]
for item in objectives:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("3. Project Scope", level=1)
doc.add_paragraph(
    "The software is designed to analyse data in a format suitable for "
    "ESP32-based temperature and humidity monitoring. The current version "
    "uses a simulated sample dataset for development and testing. "
    "Actual ESP32 hardware integration and live sensor data collection "
    "are outside the scope of this software implementation."
)

doc.add_heading("4. Tools and Technologies", level=1)
tools = [
    "Ubuntu Linux through Windows Subsystem for Linux (WSL)",
    "Python programming language",
    "Pandas for data handling",
    "NumPy for numerical operations",
    "Matplotlib for graph generation",
    "Seaborn for statistical visualisation support",
    "Pytest for software testing",
    "Nano for terminal-based file editing"
]
for item in tools:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("5. System Methodology", level=1)
steps = [
    ("Data Input", "Read temperature and humidity records from a CSV file."),
    ("Data Cleaning", "Remove rows containing missing values."),
    ("Statistical Analysis", "Calculate mean, median, minimum, maximum, variance and standard deviation."),
    ("Correlation Analysis", "Calculate the correlation between temperature and humidity."),
    ("Visualisation", "Generate separate graphs for temperature and humidity."),
    ("Output Generation", "Save cleaned data, graphs and a text analysis report."),
    ("Logging", "Record execution status and errors in the log file.")
]
for heading, description in steps:
    p = doc.add_paragraph()
    p.add_run(heading + ": ").bold = True
    p.add_run(description)

doc.add_heading("6. Project Modules", level=1)
modules = [
    ("data_processing.py", "Loads the CSV dataset and removes missing values."),
    ("statistical_analysis.py", "Calculates statistical measures and correlation."),
    ("visualization.py", "Creates temperature and humidity graphs."),
    ("main.py", "Coordinates the complete analysis workflow.")
]
for name, description in modules:
    p = doc.add_paragraph()
    p.add_run(name + ": ").bold = True
    p.add_run(description)

doc.add_heading("7. Linux Implementation", level=1)
doc.add_paragraph(
    "Linux commands are used to create directories, manage files, "
    "navigate the project structure, inspect datasets, search for files, "
    "and execute shell scripts. A Python virtual environment is used "
    "to manage project dependencies."
)

doc.add_heading("8. Expected Outputs", level=1)
outputs = [
    "cleaned_data.csv – cleaned temperature and humidity records.",
    "temperature_graph.png – temperature variation over time.",
    "humidity_graph.png – humidity variation over time.",
    "analysis_report.txt – calculated statistical results.",
    "execution.log – execution information and error records."
]
for item in outputs:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("9. Testing", level=1)
doc.add_paragraph(
    "Pytest is used to test the statistical analysis functions. "
    "The tests check calculated averages and the correlation result "
    "using a small sample dataset. Test outcomes should be recorded "
    "after running the test suite."
)

doc.add_heading("10. Conclusion", level=1)
doc.add_paragraph(
    "The project demonstrates a structured approach to data analysis "
    "using Python and Linux. It combines file management, modular "
    "programming, statistical calculations, visualisation, logging "
    "and testing. The software can later be extended to process "
    "actual ESP32 sensor readings."
)

# Footer
for section in doc.sections:
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run("Temperature and Humidity Analysis Project")

# Save document
output_path = "docs/project_documentation.docx"
doc.save(output_path)

print("Project documentation created successfully!")
print(f"Saved to: {output_path}")
