# Factory Monitoring SCADA Dashboard - Streamlit Dashboard


import streamlit as st
import pandas as pd
import psycopg2
from streamlit_autorefresh import st_autorefresh

DB_HOST = "localhost"
DB_PORT = "8118"
DB_NAME = "scada_demo"
DB_USER = "postgres"

def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )


st.set_page_config(
    page_title="SCADA Factory Dashboard",
    layout="wide"
)

st.title("Factory Monitoring SCADA Dashboard")
st.write("This dashboard simulates a simple SCADA monitoring system for factory machines.")
DB_PASSWORD = st.sidebar.text_input(
    "Enter PostgreSQL password",
    type="password"
)

if not DB_PASSWORD:
    st.warning("Please enter your PostgreSQL password in the sidebar.")
    st.stop()
# Refresh dashboard every 5 seconds
st_autorefresh(interval=5000, key="dashboard_refresh")

conn = get_connection()

query = """
SELECT *
FROM machine_data
ORDER BY created_at DESC
LIMIT 100;
"""

df = pd.read_sql(query, conn)
conn.close()

if df.empty:
    st.warning("No machine data found. Please run simulate_data.py first.")
else:
    latest_data = df.drop_duplicates(subset=["machine_id"], keep="first")
    alarm_count = df[df["alarm_status"] != "NORMAL"].shape[0]
    avg_temperature = round(df["temperature"].mean(), 2)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", len(df))
    col2.metric("Alarm Count", alarm_count)
    col3.metric("Average Temperature", f"{avg_temperature} °C")

    st.subheader("Latest Machine Status")
    st.dataframe(
        latest_data[["machine_id", "temperature", "pressure", "motor_status", "alarm_status", "created_at"]],
        use_container_width=True
    )

    st.subheader("Temperature Trend")
    chart_df = df.sort_values("created_at")
    st.line_chart(
        chart_df,
        x="created_at",
        y="temperature"
    )
 
    st.subheader("All Recent Machine Data")
    st.dataframe(df, use_container_width=True)
    st.subheader("Alarm Log")

    alarm_df = df[df["alarm_status"] != "NORMAL"]

    if alarm_df.empty:
        st.success("No active alarms.")
    else:
        st.warning(f"{len(alarm_df)} alarm records found.")
        st.dataframe(
            alarm_df[["machine_id", "temperature", "pressure", "motor_status", "alarm_status", "created_at"]],
            use_container_width=True
        )
