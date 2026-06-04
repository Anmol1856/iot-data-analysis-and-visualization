def analyze_data(df):

    print("\n Dataset Summary")

    print(f"Total Records : {len(df)}")
    print(f"Average Temp  : {df['temp'].mean():.2f} °C")
    print(f"Maximum Temp  : {df['temp'].max()} °C")
    print(f"Minimum Temp  : {df['temp'].min()} °C")

    print("\n Location Analysis")

    location_stats = df.groupby('out/in')['temp'].agg(
        ['mean', 'min', 'max', 'std']
    )

    print(location_stats)

    print("\n Hourly Analysis")

    df['hour'] = df['noted_date'].dt.hour

    hourly_avg = df.groupby('hour')['temp'].mean()

    print(hourly_avg)

    return location_stats