def get_trend(yearly):

    start = yearly.iloc[0]["AverageTemperature"]
    end = yearly.iloc[-1]["AverageTemperature"]

    change = end - start

    if change > 1:
        return "Significant warming trend"
    elif change > 0:
        return "Moderate warming trend"
    else:
        return "Stable temperature pattern"