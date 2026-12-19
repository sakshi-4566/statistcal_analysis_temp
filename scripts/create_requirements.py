
from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

section = doc.sections[0]
section.top_margin = Inches(0.8)
section.bottom_margin = Inches(0.8)

title = doc.add_heading("PROJECT REQUIREMENTS", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_paragraph(
    "Statistical Analysis of Temperature and Humidity Variations"
)
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_heading("1. Introduction", level=1)
doc.add_paragraph(
    "This document describes the hardware, software and functional "
    "requirements for the temperature and humidity data analysis project. "
    "The current implementation uses simulated sensor data."
)

doc.add_heading("2. Software Requirements", level=1)

software = [
    "Operating System: Ubuntu Linux (WSL)",
    "Programming Language: Python 3",
    "Data Processing: Pandas",
    "Numerical Operations: NumPy",
    "Data Visualisation: Matplotlib and Seaborn",
    "Testing Framework: Pytest",
    "Document Generation: python-docx",
    "Code Editor: Nano or any compatible text editor"
]

for item in software:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("3. Hardware Requirements", level=1)
hardware = [
    "A computer capable of running Windows and WSL.",
    "Sufficient memory and storage to run Python and its libraries.",
    "ESP32 development board for future sensor integration.",
    "Compatible temperature and humidity sensor for future live data collection."
]
for item in hardware:
    doc.add_paragraph(item, style="List Bullet")

doc.add_paragraph(
    "Note: ESP32 and the environmental sensor are intended for future "
    "hardware integration. They are not required to run the current "
    "software version with its simulated CSV dataset."
)

doc.add_heading("4. Functional Requirements", level=1)
functional = [
    "The system shall read data from a CSV file.",
    "The system shall identify and remove rows containing missing values.",
    "The system shall calculate mean and median values.",
    "The system shall calculate minimum and maximum values.",
    "The system shall calculate variance and standard deviation.",
    "The system shall calculate temperature-humidity correlation.",
    "The system shall generate temperature and humidity graphs.",
    "The system shall save cleaned data and analysis reports.",
    "The system shall maintain an execution log."
]
for item in functional:
    doc.add_paragraph(item, style="List Number")

doc.add_heading("5. Non-Functional Requirements", level=1)
non_functional = [
    "Usability: The project should be simple to execute using a shell script.",
    "Maintainability: Code should be organised into separate modules.",
    "Reliability: Errors should be recorded in the execution log.",
    "Portability: The software should run in a compatible Python environment.",
    "Readability: Source code and documentation should be clearly organised."
]
for item in non_functional:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("6. Input Requirements", level=1)
doc.add_paragraph(
    "The input file is sensor_data.csv. It contains three columns: "
    "timestamp, temperature and humidity. Temperature values are expressed "
    "in degrees Celsius and humidity values are expressed as percentages."
)

doc.add_heading("7. Output Requirements", level=1)
outputs = [
    "Cleaned CSV dataset",
    "Temperature variation graph",
    "Humidity variation graph",
    "Statistical analysis report",
    "Execution log"
]
for item in outputs:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("8. Dependencies", level=1)
doc.add_paragraph(
    "The project requires Python libraries including pandas, numpy, "
    "matplotlib, seaborn, pytest and python-docx. These dependencies "
    "are managed through the project's Python environment."
)

doc.add_heading("9. Conclusion", level=1)
doc.add_paragraph(
    "These requirements define the environment and functionality needed "
    "to operate and maintain the software. The system is designed so that "
    "actual ESP32 sensor readings can be integrated in a future version."
)

for section in doc.sections:
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run("Project Requirements Document")

doc.save("docs/requirements.docx")

print("Requirements document created successfully!")
