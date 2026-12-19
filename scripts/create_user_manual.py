
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Table, TableStyle, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER

output_file = "docs/user_manual.pdf"

doc = SimpleDocTemplate(
    output_file,
    pagesize=A4,
    rightMargin=0.7 * inch,
    leftMargin=0.7 * inch,
    topMargin=0.7 * inch,
    bottomMargin=0.7 * inch
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "CustomTitle",
    parent=styles["Title"],
    alignment=TA_CENTER,
    fontSize=20,
    leading=25,
    spaceAfter=18
)

story = []

story.append(Paragraph(
    "USER MANUAL",
    title_style
))
story.append(Paragraph(
    "Statistical Analysis of Temperature and Humidity Variations",
    styles["Heading2"]
))
story.append(Spacer(1, 15))

sections = [
    ("1. Introduction",
     "This manual explains how to install, configure and operate the "
     "Temperature and Humidity Analysis project. The current version "
     "uses simulated sample data for software testing."),

    ("2. System Requirements",
     "The project requires Ubuntu Linux through WSL, Python 3, a working "
     "internet connection for initial package installation, and sufficient "
     "storage for the project files and generated outputs."),

    ("3. Installation",
     "Open the Ubuntu terminal and navigate to the project directory. "
     "Activate the virtual environment using: "
     "<br/><b>source venv/bin/activate</b><br/>"
     "Install the dependencies using: "
     "<br/><b>pip install -r docs/requirements.txt</b>"),

    ("4. Input Dataset",
     "The input file is stored at data/input/sensor_data.csv. "
     "It contains timestamp, temperature and humidity columns. "
     "Temperature is measured in degrees Celsius and humidity in percent. "
     "The current dataset is simulated, not collected from an actual ESP32."),

    ("5. Running the Project",
     "Navigate to the project root directory and execute: "
     "<br/><b>./scripts/run.sh</b><br/>"
     "The shell script activates the virtual environment and runs "
     "the main Python program."),

    ("6. Generated Outputs",
     "After successful execution, the project generates a cleaned CSV file "
     "in data/processed, temperature and humidity graphs in results/output, "
     "and a statistical report in results/reports."),

    ("7. Understanding the Analysis",
     "Mean represents the average value. Median represents the middle value. "
     "Minimum and maximum indicate the lowest and highest observations. "
     "Variance and standard deviation describe data spread. Correlation "
     "indicates the strength and direction of the linear relationship "
     "between temperature and humidity."),

    ("8. Testing",
     "To run the automated tests, activate the virtual environment and enter: "
     "<br/><b>python -m pytest tests/ -v</b><br/>"
     "The test suite checks the statistical calculation functions."),

    ("9. Troubleshooting",
     "If a Python module is missing, activate the virtual environment and "
     "install the dependencies. If the input file cannot be found, check "
     "that sensor_data.csv exists in data/input. If the shell script cannot "
     "execute, run chmod +x scripts/run.sh and try again."),

    ("10. Future Improvements",
     "Future versions can connect to an ESP32 device, collect live sensor "
     "readings, store real-time data and extend the visualisation features."),

    ("11. Conclusion",
     "This project provides a structured software workflow for processing "
     "and analysing temperature and humidity data using Linux and Python.")
]

for heading, content in sections:
    story.append(Paragraph(heading, styles["Heading2"]))
    story.append(Spacer(1, 5))
    story.append(Paragraph(content, styles["BodyText"]))
    story.append(Spacer(1, 12))

doc.build(story)

print("User manual PDF created successfully!")
print("Saved to:", output_file)
