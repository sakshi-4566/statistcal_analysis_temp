import logging
from pathlib import Path

from modules.data_processing import load_data, clean_data
from modules.statistical_analysis import calculate_statistics, calculate_correlation
from modules.visualization import plot_temperature, plot_humidity


# Project directory
ROOT_DIR = Path(__file__).resolve().parent.parent

# Read configuration file
def load_settings():

    settings = {}

    config_path = ROOT_DIR / "config/settings.conf"

    with open(config_path, "r") as file:
        for line in file:
            line = line.strip()

            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                settings[key.strip()] = value.strip()

    return settings


# Configure logging
logging.basicConfig(
    filename=ROOT_DIR / "logs/execution.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():

    try:

        settings = load_settings()

        print("\n======================================")
        print(" TEMPERATURE AND HUMIDITY ANALYSIS")
        print("======================================")

        input_file = ROOT_DIR / settings["INPUT_FILE"]
        processed_file = ROOT_DIR / settings["PROCESSED_FILE"]
        output_dir = ROOT_DIR / settings["OUTPUT_DIRECTORY"]
        report_dir = ROOT_DIR / settings["REPORT_DIRECTORY"]

        output_dir.mkdir(parents=True, exist_ok=True)
        processed_file.parent.mkdir(parents=True, exist_ok=True)
        report_dir.mkdir(parents=True, exist_ok=True)

        # Load and clean data
        data = load_data(input_file)
        data = clean_data(data)

        print("\nDataset loaded and cleaned successfully.")

        data.to_csv(processed_file, index=False)

        # Calculate statistics
        statistics = calculate_statistics(data)
        correlation = calculate_correlation(data)

        report_lines = [
            "TEMPERATURE AND HUMIDITY ANALYSIS",
            "SIMULATED DATA - FOR SOFTWARE TESTING",
            "=" * 40
        ]

        for variable, values in statistics.items():

            print(f"\n{variable.upper()}")

            report_lines.append(f"\n{variable.upper()}")

            for measure, value in values.items():

                print(f"{measure}: {value:.2f}")
                report_lines.append(f"{measure}: {value:.2f}")

        print(f"\nTemperature-Humidity Correlation: {correlation:.2f}")

        report_lines.append(
            f"\nTemperature-Humidity Correlation: {correlation:.2f}"
        )

        # Generate graphs
        plot_temperature(
            data,
            output_dir / "temperature_graph.png"
        )

        plot_humidity(
            data,
            output_dir / "humidity_graph.png"
        )

        # Save report
        report_file = report_dir / "analysis_report.txt"

        with open(report_file, "w") as file:
            file.write("\n".join(report_lines))

        print("\nAnalysis completed successfully!")
        print("Graphs and report saved.")

        logging.info("Analysis completed successfully.")

    except Exception as error:

        print(f"\nError: {error}")
        logging.exception("Project execution failed.")


if __name__ == "__main__":
    main()
