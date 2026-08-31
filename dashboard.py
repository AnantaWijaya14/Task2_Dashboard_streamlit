import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Superstore", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv(
        "superstore.csv",
        encoding="windows-1252"
    )

    df["Order Date"] = pd.to_datetime(df["Order Date"])
    return df

df = load_data()

st.title("Dashboard Analisis Data Superstore")

st.sidebar.header("Pengaturan")

chart_type = st.sidebar.radio(
    "Pilih Jenis Grafik",
    ["Bar Chart", "Line Chart", "Scatter Plot"]
)

selected_column = st.sidebar.text_input(
    "Masukkan Nama Variabel",
    "Sales"
).strip()

selected_category = st.sidebar.multiselect(
    "Filter Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)

selected_region = st.sidebar.multiselect(
    "Filter Region",
    df["Region"].unique(),
    default=df["Region"].unique()
)

show_stats = st.sidebar.button("Tampilkan Statistik")

df = df[
    (df["Category"].isin(selected_category))
    & (df["Region"].isin(selected_region))
]

valid_columns = ["Sales", "Profit", "Quantity", "Discount"]

if selected_column not in valid_columns:
    st.error(
        "Gunakan salah satu variabel berikut: Sales, Profit, Quantity, atau Discount"
    )
    st.stop()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Sales",
    f"{df['Sales'].sum():,.0f}"
)

col2.metric(
    "Total Profit",
    f"{df['Profit'].sum():,.0f}"
)

col3.metric(
    "Jumlah Data",
    len(df)
)

st.subheader(f"Analisis Variabel: {selected_column}")

if chart_type == "Bar Chart":

    chart_data = (
        df.groupby("Category")[selected_column]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        chart_data,
        x="Category",
        y=selected_column,
        hover_data=[selected_column]
    )

elif chart_type == "Line Chart":

    chart_data = (
        df.groupby(
            pd.Grouper(key="Order Date", freq="ME")
        )[selected_column]
        .sum()
        .reset_index()
    )

    fig = px.line(
        chart_data,
        x="Order Date",
        y=selected_column,
        markers=True,
        hover_data=[selected_column]
    )

else:

    fig = px.scatter(
        df,
        x="Sales",
        y="Profit",
        color="Category",
        hover_data=[
            "Sub-Category",
            "Region",
            "Sales",
            "Profit"
        ]
    )

fig.update_traces(
    hovertemplate="<b>%{x}</b><br>Nilai: %{y}<extra></extra>"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

if show_stats:

    st.subheader(
        f"Ringkasan Statistik {selected_column}"
    )

    st.dataframe(
        df[selected_column]
        .describe()
        .to_frame()
    )
