from src.data_loader import load_data
from src.analyzer import analyze_data

from src.visualizer import (
    temperature_trend,
    temperature_histogram,
    indoor_outdoor_boxplot,
    correlation_heatmap,
    dashboard
)

df = load_data(
    "data/IOT-temp.csv"
)

analyze_data(df)

temperature_trend(df)
temperature_histogram(df)
indoor_outdoor_boxplot(df)
correlation_heatmap(df)
dashboard(df)

print(
    "\nAll visualizations generated successfully."
)