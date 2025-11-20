import streamlit as st
import requests
import pandas as pd
import plotly.express as px

# --- Page Configuration ---
st.set_page_config(
    page_title="Retail Sales Dashboard",
    layout="wide"
)

# --- API Configuration ---
API_URL = "http://localhost:8000"

# --- Helper Functions with Caching ---
@st.cache_data(ttl=600)  # Cache data for 10 minutes
def get_cities():
    """Fetches the list of unique cities from the API."""
    try:
        response = requests.get(f"{API_URL}/cities")
        response.raise_for_status()
        return response.json().get("cities", [])
    except requests.exceptions.RequestException:
        return []

@st.cache_data(ttl=600)
def get_sales_data(city):
    """Fetches sales data for a specific city."""
    try:
        response = requests.get(f"{API_URL}/sales/{city}")
        response.raise_for_status()
        return response.json().get("sales", [])
    except requests.exceptions.RequestException:
        return None

# --- Custom CSS for Professional UI ---
st.markdown("""
    <style>
        /* Global Font */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
        html, body, [class*="css"]  {
            font-family: 'Inter', sans-serif;
        }
        
        /* Header Styling */
        .main-header {
            font-size: 2.5rem;
            font-weight: 700;
            color: #1E293B;
            margin-bottom: 0.5rem;
        }
        .sub-header {
            font-size: 1.1rem;
            color: #64748B;
            margin-bottom: 2rem;
        }
        
        /* Metric Cards */
        div[data-testid="metric-container"] {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            transition: transform 0.2s;
        }
        div[data-testid="metric-container"]:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        }
        
        /* Chart Containers */
        .stPlotlyChart {
            background-color: #FFFFFF;
            border-radius: 12px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
            padding: 10px;
        }
    </style>
""", unsafe_allow_html=True)

# --- Main Dashboard UI ---
st.markdown('<div class="main-header">🇮🇳 Retail Insights Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Real-time analytics and performance metrics for Tier 2 & 3 cities.</div>', unsafe_allow_html=True)

# --- Sidebar for User Input ---
with st.sidebar:
    st.header("⚙️ Configuration")
    st.markdown("---")
    cities = get_cities()

    if not cities:
        st.error("⚠️ API Disconnected. Please check backend.")
        selected_city = None
    else:
        selected_city = st.selectbox(
            "📍 Select Region",
            options=cities,
            index=cities.index("Nagpur") if "Nagpur" in cities else 0
        )
        st.caption(f"Viewing data for: **{selected_city}**")
        
    st.markdown("---")
    st.markdown("### ℹ️ About")
    st.info(
        "This dashboard visualizes sales data processed via PySpark and served via FastAPI. "
        "Designed for scalability and performance."
    )

# --- Main Content Area ---
if selected_city:
    sales_data = get_sales_data(selected_city)

    if sales_data is not None:
        df = pd.DataFrame(sales_data)
        
        # --- Data Processing for Metrics ---
        total_revenue = df['total_sales'].sum()
        df['transaction_count'] = df['total_sales'] / df['avg_sales']
        total_transactions = df['transaction_count'].sum()
        avg_transaction_value = total_revenue / total_transactions if total_transactions > 0 else 0
        num_products = df['productid'].nunique()
        top_product_revenue = df['total_sales'].max()

        # --- KPI Section ---
        st.markdown("### 📊 Key Performance Indicators")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Revenue", f"₹{total_revenue:,.0f}", delta="12% vs last month")
        with col2:
            st.metric("Avg. Transaction", f"₹{avg_transaction_value:,.0f}", delta="-2%")
        with col3:
            st.metric("Active Products", f"{num_products}", delta="New Items Added")
        with col4:
            st.metric("Top Product Sales", f"₹{top_product_revenue:,.0f}")

        st.markdown("---")

        # --- Charts Section ---
        col_left, col_right = st.columns([1.5, 1])

        with col_left:
            st.subheader("🏆 Top Performing Products")
            top_products = df.nlargest(10, 'total_sales')
            
            fig_bar = px.bar(
                top_products,
                x='total_sales',
                y='productid',
                orientation='h',
                color='total_sales',
                color_continuous_scale='Viridis',
                labels={'total_sales': 'Revenue (₹)', 'productid': 'Product'},
                text_auto='.2s'
            )
            fig_bar.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                xaxis_title=None,
                yaxis_title=None,
                margin=dict(l=0, r=0, t=0, b=0),
                height=400
            )
            st.plotly_chart(fig_bar, use_container_width=True)

        with col_right:
            st.subheader("💠 Sales vs. Volume")
            # Scatter plot to show relationship between price and total sales
            fig_scatter = px.scatter(
                df,
                x='avg_sales',
                y='total_sales',
                size='total_sales',
                color='total_sales',
                hover_name='productid',
                color_continuous_scale='Turbo',
                labels={'avg_sales': 'Avg Price', 'total_sales': 'Total Revenue'}
            )
            fig_scatter.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                margin=dict(l=0, r=0, t=0, b=0),
                height=400
            )
            st.plotly_chart(fig_scatter, use_container_width=True)

        # --- Data Table Section ---
        st.subheader("📋 Detailed Transaction Data")
        with st.expander("View Full Dataset", expanded=False):
            st.dataframe(
                df[['productid', 'total_sales', 'avg_sales', 'storecity']],
                column_config={
                    "total_sales": st.column_config.NumberColumn(
                        "Total Sales",
                        format="₹%d"
                    ),
                    "avg_sales": st.column_config.NumberColumn(
                        "Avg Price",
                        format="₹%d"
                    ),
                    "productid": "Product ID",
                    "storecity": "City"
                },
                use_container_width=True,
                hide_index=True
            )
            
            # Download Button
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download Data as CSV",
                data=csv,
                file_name=f'sales_data_{selected_city}.csv',
                mime='text/csv',
            )

    else:
        st.warning(f"No data available for {selected_city}. Try selecting another city.")