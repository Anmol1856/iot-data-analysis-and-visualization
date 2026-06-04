import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("darkgrid")


def temperature_trend(df):

    daily = (
        df.groupby(df['noted_date'].dt.date)['temp']
        .mean()
    )

    plt.figure(figsize=(12,6))

    daily.plot()

    plt.title("Average Temperature Trend")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")

    plt.tight_layout()

    plt.savefig(
        "outputs/temperature_trend.png"
    )

    plt.close()


def temperature_histogram(df):

    plt.figure(figsize=(10,6))

    plt.hist(
        df['temp'],
        bins=25
    )

    plt.title("Temperature Distribution")
    plt.xlabel("Temperature (°C)")
    plt.ylabel("Frequency")

    plt.tight_layout()

    plt.savefig(
        "outputs/temperature_histogram.png"
    )

    plt.close()


def indoor_outdoor_boxplot(df):

    plt.figure(figsize=(8,6))

    sns.boxplot(
        data=df,
        x='out/in',
        y='temp'
    )

    plt.title("Indoor vs Outdoor Temperature")

    plt.tight_layout()

    plt.savefig(
        "outputs/indoor_outdoor_boxplot.png"
    )

    plt.close()


def correlation_heatmap(df):

    df['hour'] = df['noted_date'].dt.hour
    df['day'] = df['noted_date'].dt.day

    corr = df[
        ['temp', 'hour', 'day']
    ].corr()

    plt.figure(figsize=(8,6))

    sns.heatmap(
        corr,
        annot=True,
        cmap='coolwarm'
    )

    plt.title("Correlation Heatmap")

    plt.tight_layout()

    plt.savefig(
        "outputs/correlation_heatmap.png"
    )

    plt.close()


def dashboard(df):

    fig, axes = plt.subplots(
        2,
        2,
        figsize=(14,10)
    )

    sns.histplot(
        df['temp'],
        ax=axes[0,0]
    )

    sns.boxplot(
        data=df,
        x='out/in',
        y='temp',
        ax=axes[0,1]
    )

    hourly = (
        df.groupby(
            df['noted_date'].dt.hour
        )['temp']
        .mean()
    )

    hourly.plot(
        ax=axes[1,0]
    )

    corr = (
        df.assign(
            hour=df['noted_date'].dt.hour
        )
        [['temp','hour']]
        .corr()
    )

    sns.heatmap(
        corr,
        annot=True,
        ax=axes[1,1]
    )

    plt.tight_layout()

    plt.savefig(
        "outputs/dashboard.png"
    )

    plt.close()