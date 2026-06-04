# IoT Temperature Data Analysis and Visualization

## Project Overview

This project performs advanced analysis and visualization of IoT temperature sensor data using Python. The dataset contains temperature readings collected from indoor and outdoor environments. The project applies data preprocessing, statistical analysis, and visualization techniques to extract meaningful insights from sensor measurements.

## Objectives

* Load and preprocess IoT sensor data.
* Perform statistical analysis on temperature readings.
* Analyze indoor and outdoor temperature patterns.
* Study temperature variation over time.
* Generate professional visualizations and dashboards.
* Extract useful insights from large-scale sensor data.

## Dataset Information

Dataset Name: IoT Temperature Dataset

Features:

* id : Unique sensor record identifier
* room_id/id : Room or device identifier
* noted_date : Timestamp of measurement
* temp : Temperature reading (°C)
* out/in : Indicates whether reading was taken indoors or outdoors

Total Records: 97,606

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn

## Project Structure

data-analysis-visualization

data
notebooks
outputs
src
main.py
README.md
requirements.txt

## Analysis Performed

### Statistical Analysis

* Total number of records
* Average temperature
* Maximum temperature
* Minimum temperature
* Indoor and outdoor temperature comparison

### Time-Series Analysis

Temperature trends were analyzed over time to identify variations and patterns in sensor readings.

### Distribution Analysis

Histogram visualization was used to understand the frequency distribution of temperature values.

### Indoor vs Outdoor Analysis

Box plots were generated to compare indoor and outdoor temperature distributions and identify variations.

### Correlation Analysis

Correlation heatmaps were used to investigate relationships among engineered features such as temperature, day, and hour.

### Dashboard Visualization

A combined dashboard was generated to provide a consolidated view of all major analyses.

## Visualizations Generated

1. Temperature Trend Graph
2. Temperature Distribution Histogram
3. Indoor vs Outdoor Temperature Box Plot
4. Correlation Heatmap
5. Integrated Analytics Dashboard

## Key Findings

* Average Temperature: 35.05 °C
* Maximum Temperature: 51 °C
* Minimum Temperature: 21 °C
* Outdoor environments recorded higher average temperatures than indoor environments.
* Temperature values exhibited measurable variations throughout different periods of the day.
* Statistical and visual analysis helped identify temperature behavior patterns across the dataset.

## How to Run

Install dependencies:

pip install -r requirements.txt

Run the project:

python main.py

Generated visualizations will be saved in the outputs folder.

## Future Improvements

* Real-time IoT data integration
* Sensor anomaly detection
* Predictive temperature forecasting
* Interactive dashboards using Plotly or Streamlit
* Machine learning based environmental analysis

## Author

Python Data Analysis and Visualization Project using IoT Sensor Data.
