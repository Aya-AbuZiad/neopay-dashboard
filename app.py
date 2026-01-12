import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="UAE Payments 2023-2024 Audit",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- STYLING ---
st.markdown("""
    <style>
    .main {
        background-color: #f8fafc;
    }
    .stMetric {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1);
        border: 1px solid #e2e8f0;
    }
    .kpi-title {
        color: #64748b;
        font-size: 0.8rem;
        font-weight: bold;
        text-transform: uppercase;
        margin-bottom: 5px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- DATA PREPARATION ---
performance_data = pd.DataFrame({
    'Period': ['2022 Actual', '2023 Actual', '2024 Recorded'],
    'Value': [5.2, 7.5, 10.8],
    'Label': ['Post-Pandemic', 'Growth Phase', 'Current Peak']
})

category_data = pd.DataFrame({
    'Category': ['Apparel', 'Electronics', 'Home Care', 'Grocery', 'Other'],
    'Share': [33.6, 26.5, 13.0, 12.0, 14.9]
})

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/c/cb/Mashreq_Bank_Logo.svg/2560px-Mashreq_Bank_Logo.svg.png", width=200)
    st.title("Navigation")
    page = st.radio("Go to:", ["23/24 Performance", "Neopay Internal Audit"])
    
    st.divider()
    st.info("**Context:** Data points verified via EZDubai 2024 Report & CBUAE Audit.")

# --- HEADER ---
st.title("📊 2023-2024 Market Report")
st.subheader("Actuals & Performance Benchmarks for Neopay")

# --- TOP KPI STRIP ---
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("2024 Market Size", "$10.8B", "Actual")
with col2:
    st.metric("YoY Growth", "+44%", "2023 vs 2024")
with col3:
    st.metric("Neopay Volume", "400M", "2023 TXNS")
with col4:
    st.metric("Youth Share", "94.1%", "Under 34")

st.divider()

if page == "23/24 Performance":
    row1_col1, row1_col2 = st.columns([2, 1])
    
    with row1_col1:
        st.markdown("### Revenue Evolution (USD Billions)")
        fig_growth = px.bar(
            performance_data, 
            x='Period', 
            y='Value', 
            text='Value',
            color_discrete_sequence=['#3b82f6'],
            template="simple_white"
        )
        fig_growth.update_traces(texttemplate='%{text}B', textposition='outside')
        fig_growth.update_layout(yaxis_visible=False, height=400)
        st.plotly_chart(fig_growth, use_container_width=True)
        
    with row1_col2:
        st.markdown("### 2024 Category Mix")
        fig_pie = px.pie(
            category_data, 
            values='Share', 
            names='Category',
            hole=0.5,
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig_pie.update_layout(height=400, showlegend=True)
        st.plotly_chart(fig_pie, use_container_width=True)

    st.divider()
    
    row2_col1, row2_col2 = st.columns(2)
    with row2_col1:
        st.success("#### 📱 The Mobile Dominance (2024)")
        st.write("""
        Males accounted for **82.2%** of e-commerce transactions in the electronics sector. 
        The 2024 data shows that UAE consumers are now spending more per-capita on 
        mobile commerce than any other GCC nation.
        """)
        st.caption("Source: EZDubai 2024 Report")
        
    with row2_col2:
        st.info("#### 🛡️ Infrastructure Stability")
        st.write(f"""
        The UAE banking sector hit a record **AED 4.56 Trillion** in assets by mid-2024. 
        This liquidity directly fuels Neopay's ability to offer merchant settlements 
        at high volumes without latency.
        """)

elif page == "Neopay Internal Audit":
    st.markdown("### Neopay vs. Total Market (2023)")
    
    # Progress Bar Logic for Market Share
    neopay_vol = 400
    total_vol = 1800
    share_pct = (neopay_vol / total_vol) * 100
    
    st.write(f"**Neopay Market Contribution:** {neopay_vol}M / {total_vol}M Total UAE Digital Volume")
    st.progress(share_pct / 100)
    st.markdown(f"Neopay currently handles **{share_pct:.1f}%** of all digital transaction volume in the UAE.")
    
    st.divider()
    
    col_audit1, col_audit2 = st.columns(2)
    
    with col_audit1:
        st.markdown("#### Neopay Strategic Profile")
        st.table(pd.DataFrame({
            "Metric": ["Active Merchants", "Appointed Value", "Uptime Q4 2023", "Acquisition Year"],
            "Value": ["10,000+", "$385M", "99.99%", "2024"]
        }))
        
    with col_audit2:
        st.warning("#### 🚀 Acquisition Impact")
        st.write("""
        Following the acquisition by **Arcapita and Dgpays**, Neopay has integrated 
        'Tap-to-Phone' technology, allowing 10k+ merchants to bypass expensive POS hardware. 
        This is estimated to reduce merchant onboarding costs by **30%** in the current cycle.
        """)
        
# --- FOOTER ---
st.divider()
st.caption("Proprietary Financial Data | 2023-2024 Audit | Confidential Strategy Deck")
