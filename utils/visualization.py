import plotly.express as px

def temperature_trend_chart(yearly):

    fig = px.line(
        yearly,
        x="year",
        y="AverageTemperature",
        title="Temperature Trend",
        color_discrete_sequence=["#2ecc71"]
    )

    return fig