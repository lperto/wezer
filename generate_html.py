import calendar
import csv
from datetime import datetime

VISIBLE_MONTHS = 3


def months_before(dt, months):
    """Same day/time `months` calendar months earlier, clamped to the month's last day."""
    year_offset, month_index = divmod(dt.month - 1 - months, 12)
    year = dt.year + year_offset
    month = month_index + 1
    day = min(dt.day, calendar.monthrange(year, month)[1])
    return dt.replace(year=year, month=month, day=day)


# Read data from CSV
csv_file_path = "weather_data.csv"
timestamps = []
temperatures = []

with open(csv_file_path, "r") as csvfile:
    csv_reader = csv.reader(csvfile)
    # next(csv_reader)

    for row in csv_reader:
        timestamp = row[0]
        temperature = float(row[1])

        timestamps.append(timestamp)
        temperatures.append(temperature)

parsed_timestamps = [datetime.strptime(ts, "%Y-%m-%d %H:%M:%S") for ts in timestamps]
timestamps_ms = [dt.strftime("%Y-%m-%dT%H:%M:%S") for dt in parsed_timestamps]

# Initial view: the most recent VISIBLE_MONTHS of data (older data stays pannable).
range_end = max(parsed_timestamps)
range_start = months_before(range_end, VISIBLE_MONTHS)
visible_temps = [
    t
    for dt, t in zip(parsed_timestamps, temperatures, strict=True)
    if range_start <= dt <= range_end
]
x_range = [range_start.strftime("%Y-%m-%dT%H:%M:%S"), range_end.strftime("%Y-%m-%dT%H:%M:%S")]
y_range = [min(visible_temps) - 1, max(visible_temps) + 1]

# Generate HTML file
html_content = f"""
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Weather Data Plot</title>

    <!-- Plotly library -->
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
</head>

<body>
    <h1>Weather Data Plot</h1>

    <div id="plotContainer" style="width: 80%; height: 400px;"></div>

    <script>
        // Data from CSV
        const timestamps = {timestamps_ms};
        const xValues = timestamps.map(timestamp => new Date(timestamp));
        const temperatures = {temperatures};

        // Create the plot
        const plotContainer = document.getElementById('plotContainer');

        const trace = {{
            x: xValues,
            y: temperatures,
            type: 'scatter',
            mode: 'lines+markers',
            marker: {{ color: 'blue' }},
        }};

        const layout = {{
            title: 'Weather Data Plot',
            xaxis: {{
                title: 'Timestamps',
                type: 'date',
                range: {x_range},
            }},
            yaxis: {{
                title: 'Temperature (&deg;C)',
                range: {y_range},
            }},
        }};

        Plotly.newPlot(plotContainer, [trace], layout);
    </script>
</body>

</html>
"""

# Save HTML content to a file
html_file_path = "index.html"
with open(html_file_path, "w") as html_file:
    html_file.write(html_content)
