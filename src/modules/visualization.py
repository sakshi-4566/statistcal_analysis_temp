import matplotlib.pyplot as plt


def plot_temperature(data, output_path):

    plt.figure(figsize=(10, 5))

    plt.plot(
        data['timestamp'],
        data['temperature'],
        marker='o',
        label='Temperature'
    )

    plt.title('Temperature Variation Over Time')
    plt.xlabel('Timestamp')
    plt.ylabel('Temperature (°C)')
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    plt.savefig(output_path)
    plt.close()


def plot_humidity(data, output_path):

    plt.figure(figsize=(10, 5))

    plt.plot(
        data['timestamp'],
        data['humidity'],
        marker='o',
        label='Humidity'
    )

    plt.title('Humidity Variation Over Time')
    plt.xlabel('Timestamp')
    plt.ylabel('Humidity (%)')
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    plt.savefig(output_path)
    plt.close()
