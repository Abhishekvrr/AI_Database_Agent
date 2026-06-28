import plotly.express as px

def generate_chart(df):

    if df.empty:
        return None

    if len(df.columns) < 2:
        return None

    x = df.columns[0]
    y = df.columns[1]

    try:
        # Line Chart (date column)
        if "date" in x.lower():
            return px.line(df, x=x, y=y, title="Line Chart")

        # Pie Chart (few rows)
        elif len(df) <= 8:
            return px.pie(df, names=x, values=y, title="Pie Chart")

        # Default Bar Chart
        else:
            return px.bar(df, x=x, y=y, title="Bar Chart")

    except Exception:
        return None