import pandas as pd
import plotly.express as px
import streamlit as st #tạo bộ lọc tương tác (Dropdown, Slider, Radio button); hiển thị đồ thị động, giao diện responsive; public dự án


st.set_page_config(
    page_title="MCM Financial Dashboard",
    page_icon=":bar_chart:",
    layout="wide"
)


# title
st.title("MCM Financial Dashboard")

st.markdown(
    "Analyze the capital structure, asset structure, and financial performance of MCM"
)


# load data

@st.cache_data # hàm của Streamlit kết hợp với Python thuần -> cú pháp @st.cache_data là một Decorator (Trình trang trí) do Streamlit cung cấp để xử lý bộ nhớ đệm (Caching)
def load_data():

    df_metrics = pd.read_csv("financial_ratios_MCM.csv")

    # File is wide (one column per ratio) — melt into long format so the
    # rest of the app can filter by "metric" and plot "metric_value".
    df_metrics = df_metrics.melt(
        id_vars=["quarter", "Ticker"],
        var_name="metric",
        value_name="metric_value"
    ).rename(columns={"Ticker": "symbol"})

    return df_metrics

df_metrics = load_data()

# sidebar | khu vực hiển thị ~ navigation pane ở bên trái

st.sidebar.header("Please Filter Here:")

# symbol
symbol = df_metrics["symbol"].unique() # Tìm và lọc ra danh sách các mã cổ phiếu duy nhất (không bị trùng lặp) trong cột symbol của file dữ liệu

symbol = st.sidebar.selectbox(
    "Select the symbol:",
    options=symbol
)

# metric
available_metrics = df_metrics["metric"].unique() # Tìm và lọc ra danh sách các metric duy nhất (không bị trùng lặp) trong cột metric của file dữ liệu

selected_metric = st.sidebar.selectbox(
    "Select the metric:",
    options=available_metrics,
    format_func=lambda x: x.replace("_", " ").title()) # format hiển thị metric trên giao diện người dùng


# filter data
df_filtered = df_metrics[
    (df_metrics["symbol"] == symbol) # lọc dữ liệu theo symbol được chọn
    & (df_metrics["metric"] == selected_metric) # lọc dữ liệu theo metric được chọn
].sort_values(by="quarter")


# KPI
if not df_filtered.empty:
    latest_row = df_filtered.iloc[-1] # lấy giá trị mới nhất của metric được chọn
    latest_value = latest_row["metric_value"]

    if len(df_filtered) > 1: 

        previous_value = (df_filtered.iloc[-2]["metric_value"])
        change = latest_value - previous_value 
        change_percentage = (change / previous_value) * 100 

    else:
        change_percentage = None

    col1, col2, col3 = st.columns(3) # tạo 3 cột để hiển thị KPI

    # current value
    with col1:
        st.metric(
            label=(
                f"{selected_metric.replace('_', ' ').title()} "
                f"({latest_row['quarter']})"
            ),
            value=f"{latest_value:,.4f}", # định dạng số với dấu phẩy và 2 chữ số thập phân
            delta=f"{change_percentage:.4f}%"
                if change_percentage is not None else "N/A"
    )


    # symbol
    with col2:
        st.metric(
            label="Symbol",
            value=symbol
        )

    # latest quarter covered
    with col3:
        st.metric(
            label="Latest Quarter",
            value=latest_row["quarter"]
        )


# chart
st.divider() # tạo đường phân cách giữa các phần của giao diện người dùng

st.subheader(
    f"{selected_metric.replace('_', ' ').title()} Trend" # tạo tiêu đề phụ cho biểu đồ hiển thị xu hướng của metric được chọn
)


fig = px.line(
    df_filtered,
    x="quarter",
    y="metric_value",
    markers=True, # các dấu chấm tròn tại từng điểm dữ liệu trên đường nối
    labels={
        "quarter": "Quarter",
        "metric_value": "Value"
    }
)

fig.update_layout(
    hovermode="x unified", # hiển thị thông tin khi rê chuột
    height=450 # Cố định chiều cao của khung biểu đồ là 450 pixel
)

fig.update_traces(
    line_width=3,
    marker_size=8
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# data table

with st.expander("See details"):
    st.dataframe(
        df_filtered,
        use_container_width=True
    )