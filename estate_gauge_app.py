# app.py
# EstateGauge: Real Estate Risk & Yield Evaluator
# A Neo-Futuristic AI-Powered Real Estate Investment Analysis Dashboard

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import time
from datetime import datetime, timedelta

# ============================================================================
# 1. SETUP AND STYLING FUNCTIONS
# ============================================================================

def set_page_config():
    """Configure the Streamlit page settings."""
    st.set_page_config(
        page_title="EstateGauge | Real Estate Analysis",
        page_icon="🏢",
        layout="wide",
        initial_sidebar_state="expanded"
    )

def load_css():
    """Inject custom CSS for neo-futuristic theme."""
    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Roboto:wght@300;400;500;700&display=swap');
    
    /* Global Styles */
    .stApp {
        background-color: #0A0A0A;
        color: #d1d5db;
        font-family: 'Roboto', sans-serif;
    }
    
    /* Headers */
    h1, h2, h3 {
        font-family: 'Orbitron', sans-serif;
        color: #ffffff;
        letter-spacing: 2px;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #141414 0%, #0A0A0A 100%);
        border-right: 1px solid #a855f7;
    }
    
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #a855f7;
    }
    
    /* Custom Card Styling */
    .custom-card {
        background: linear-gradient(135deg, #141414 0%, #0A0A0A 100%);
        border: 1px solid #a855f7;
        border-radius: 15px;
        padding: 25px;
        margin: 15px 0;
        box-shadow: 0 8px 32px 0 rgba(168, 85, 247, 0.15);
        transition: all 0.3s ease;
    }
    
    .custom-card:hover {
        box-shadow: 0 12px 48px 0 rgba(168, 85, 247, 0.25);
        transform: translateY(-5px);
    }
    
    /* Metric Styling */
    [data-testid="stMetricValue"] {
        font-family: 'Orbitron', sans-serif;
        font-size: 2rem;
        color: #a855f7;
    }
    
    /* Button Styling */
    .stButton>button {
        background: linear-gradient(90deg, #a855f7 0%, #8b5cf6 100%);
        color: white;
        font-family: 'Orbitron', sans-serif;
        font-weight: 700;
        border: none;
        border-radius: 10px;
        padding: 15px 30px;
        font-size: 1.1rem;
        letter-spacing: 2px;
        box-shadow: 0 4px 15px rgba(168, 85, 247, 0.4);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        background: linear-gradient(90deg, #8b5cf6 0%, #a855f7 100%);
        box-shadow: 0 6px 25px rgba(168, 85, 247, 0.6);
        transform: translateY(-2px);
    }
    
    /* Recommendation Badge */
    .recommendation-badge {
        font-family: 'Orbitron', sans-serif;
        font-size: 3rem;
        font-weight: 900;
        text-align: center;
        padding: 30px;
        border-radius: 20px;
        margin: 20px 0;
        text-transform: uppercase;
        letter-spacing: 4px;
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
    }
    
    .strong-buy {
        background: linear-gradient(135deg, #059669 0%, #10b981 100%);
        border: 2px solid #6ee7b7;
        color: #ffffff;
    }
    
    .buy {
        background: linear-gradient(135deg, #0891b2 0%, #06b6d4 100%);
        border: 2px solid #67e8f9;
        color: #ffffff;
    }
    
    .hold {
        background: linear-gradient(135deg, #d97706 0%, #f59e0b 100%);
        border: 2px solid #fbbf24;
        color: #ffffff;
    }
    
    .avoid {
        background: linear-gradient(135deg, #dc2626 0%, #f43f5e 100%);
        border: 2px solid #fca5a5;
        color: #ffffff;
    }
    
    /* Summary Text */
    .summary-text {
        font-size: 1.2rem;
        line-height: 1.8;
        color: #d1d5db;
        text-align: center;
        padding: 20px;
        background: rgba(20, 20, 20, 0.6);
        border-radius: 10px;
        margin: 20px 0;
    }
    
    /* Impact Factor Styling */
    .impact-factor {
        background: linear-gradient(135deg, #1f1f1f 0%, #141414 100%);
        border-left: 4px solid #a855f7;
        padding: 15px;
        margin: 10px 0;
        border-radius: 8px;
    }
    
    .impact-positive {
        border-left-color: #6ee7b7;
    }
    
    .impact-negative {
        border-left-color: #f43f5e;
    }
    
    /* Score Ring */
    .score-ring {
        text-align: center;
        padding: 20px;
    }
    
    .score-value {
        font-family: 'Orbitron', sans-serif;
        font-size: 2.5rem;
        font-weight: 900;
        color: #a855f7;
    }
    
    .score-label {
        font-size: 0.9rem;
        color: #9ca3af;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Welcome Screen */
    .welcome-container {
        text-align: center;
        padding: 100px 50px;
    }
    
    .welcome-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 4rem;
        font-weight: 900;
        background: linear-gradient(90deg, #a855f7 0%, #6ee7b7 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 30px;
    }
    
    .welcome-subtitle {
        font-size: 1.5rem;
        color: #9ca3af;
        margin-bottom: 50px;
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

# ============================================================================
# 2. UI COMPONENT FUNCTIONS
# ============================================================================

def display_sidebar():
    """Render sidebar with all input parameters. Returns dict of user inputs."""
    st.sidebar.markdown("<h1 style='text-align: center; margin-bottom: 30px;'>⚙️ PARAMETERS</h1>", unsafe_allow_html=True)
    
    params = {}
    
    # Location & Property Section
    st.sidebar.markdown("### 📍 Location & Property")
    params['region'] = st.sidebar.text_input("Region", "San Francisco, CA")
    params['property_type'] = st.sidebar.selectbox(
        "Property Type", 
        ['Single Family', 'Condo', 'Townhouse', 'Multi-Family']
    )
    params['property_size'] = st.sidebar.number_input("Property Size (sqft)", 500, 10000, 1800, 100)
    params['lot_size'] = st.sidebar.number_input("Lot Size (sqft)", 0, 50000, 5000, 500)
    params['bedrooms'] = st.sidebar.number_input("Bedrooms", 1, 10, 3, 1)
    params['bathrooms'] = st.sidebar.number_input("Bathrooms", 1, 10, 2, 1)
    params['year_built'] = st.sidebar.number_input("Year Built", 1800, 2025, 1995, 1)
    
    st.sidebar.markdown("---")
    
    # Financials Section
    st.sidebar.markdown("### 💰 Financials")
    params['purchase_price'] = st.sidebar.number_input("Purchase Price ($)", 50000, 10000000, 1200000, 50000)
    params['monthly_rent'] = st.sidebar.number_input("Monthly Rent ($)", 0, 50000, 4500, 100)
    params['mortgage_rate'] = st.sidebar.number_input("Mortgage Rate (%)", 0.0, 20.0, 6.5, 0.1)
    
    st.sidebar.markdown("---")
    
    # Market Factors Section
    st.sidebar.markdown("### 📊 Market Factors")
    params['school_proximity'] = st.sidebar.slider("School Proximity (1-10)", 1, 10, 7)
    params['crime_density'] = st.sidebar.slider("Crime Density (1-10)", 1, 10, 4)
    params['gdp_growth'] = st.sidebar.number_input("Regional GDP Growth (%)", -10.0, 20.0, 2.5, 0.1)
    params['unemployment_rate'] = st.sidebar.number_input("Unemployment Rate (%)", 0.0, 30.0, 3.8, 0.1)
    params['population_growth'] = st.sidebar.number_input("Population Growth (%)", -10.0, 20.0, 1.2, 0.1)
    
    st.sidebar.markdown("---")
    
    # Analysis Button
    analyze_button = st.sidebar.button("🚀 GENERATE ANALYSIS", use_container_width=True)
    
    return params, analyze_button

def display_welcome():
    """Display welcome screen before analysis."""
    st.markdown("""
    <div class='welcome-container'>
        <div class='welcome-title'>ESTATEGAUGE</div>
        <div class='welcome-subtitle'>Real Estate Risk & Yield Evaluator</div>
        <p style='font-size: 1.2rem; color: #6b7280; max-width: 800px; margin: 0 auto;'>
            Powered by advanced AI algorithms, EstateGauge provides comprehensive 
            investment analysis for real estate properties. Configure your parameters 
            in the sidebar and click <strong style='color: #a855f7;'>GENERATE ANALYSIS</strong> 
            to unlock deep insights into risk, yield, and ROI projections.
        </p>
    </div>
    """, unsafe_allow_html=True)

def display_dashboard(result):
    """Render the complete analysis dashboard."""
    
    # A. Overall Recommendation
    rec_class = result['recommendation'].lower().replace(' ', '-')
    st.markdown(f"""
    <div class='recommendation-badge {rec_class}'>
        {result['recommendation']}
    </div>
    <div class='summary-text'>
        {result['summary']}
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # B. Key Metrics Grid
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "5-Year ROI", 
            f"{result['predicted_roi']:.1f}%",
            f"{result['roi_delta']:.1f}% vs avg"
        )
    
    with col2:
        st.metric(
            "Annual Yield", 
            f"{result['annual_yield']:.2f}%",
            f"{result['yield_delta']:.2f}% vs avg"
        )
    
    with col3:
        st.metric(
            "Risk Score", 
            f"{result['risk_score']:.1f}/10",
            f"{result['risk_delta']:.1f} vs avg",
            delta_color="inverse"
        )
    
    with col4:
        st.metric(
            "AI Confidence", 
            f"{result['ai_confidence']:.1f}/10"
        )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # C. First Chart Row
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.markdown("<div class='custom-card'>", unsafe_allow_html=True)
        st.markdown("### 📈 Property Value Forecast")
        st.plotly_chart(result['price_chart'], use_container_width=True, config={'displayModeBar': False})
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='custom-card'>", unsafe_allow_html=True)
        st.markdown("### 🎯 Risk Factor Analysis")
        st.plotly_chart(result['risk_chart'], use_container_width=True, config={'displayModeBar': False})
        st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # D. Second Chart/Info Row
    col1, col2 = st.columns([2, 3])
    
    with col1:
        # Location Insights
        st.markdown("<div class='custom-card'>", unsafe_allow_html=True)
        st.markdown("### 📍 Location Insights")
        
        loc_col1, loc_col2 = st.columns(2)
        with loc_col1:
            st.markdown(f"""
            <div class='score-ring'>
                <div class='score-value'>{result['walkability']}</div>
                <div class='score-label'>Walkability</div>
            </div>
            """, unsafe_allow_html=True)
        
        with loc_col2:
            st.markdown(f"""
            <div class='score-ring'>
                <div class='score-value'>{result['transit_score']}</div>
                <div class='score-label'>Transit Score</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown(f"<p style='text-align: center; color: #9ca3af; margin-top: 15px;'>{result['location_summary']}</p>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Yield Breakdown
        st.markdown("<div class='custom-card'>", unsafe_allow_html=True)
        st.markdown("### 💵 Yield Breakdown")
        st.plotly_chart(result['yield_chart'], use_container_width=True, config={'displayModeBar': False})
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='custom-card'>", unsafe_allow_html=True)
        st.markdown("### 📊 Comparative Analysis")
        st.plotly_chart(result['comparative_chart'], use_container_width=True, config={'displayModeBar': False})
        st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # E. Key Prediction Drivers
    st.markdown("<div class='custom-card'>", unsafe_allow_html=True)
    st.markdown("### 🔑 Key Prediction Drivers")
    st.markdown("<p style='color: #9ca3af; margin-bottom: 20px;'>Top factors influencing your investment analysis:</p>", unsafe_allow_html=True)
    
    for driver in result['key_drivers']:
        impact_class = 'impact-positive' if driver['impact'] > 0 else 'impact-negative'
        impact_color = '#6ee7b7' if driver['impact'] > 0 else '#f43f5e'
        impact_sign = '+' if driver['impact'] > 0 else ''
        
        st.markdown(f"""
        <div class='impact-factor {impact_class}'>
            <div style='display: flex; justify-content: space-between; align-items: center;'>
                <div>
                    <strong style='font-size: 1.1rem; color: #ffffff;'>{driver['name']}</strong>
                    <p style='margin: 5px 0 0 0; color: #9ca3af;'>{driver['explanation']}</p>
                </div>
                <div style='text-align: right;'>
                    <div style='font-family: Orbitron; font-size: 1.5rem; font-weight: 700; color: {impact_color};'>
                        {impact_sign}{driver['impact']:.1f}
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Progress bar for visual impact
        progress_value = abs(driver['impact']) / 10.0
        st.progress(progress_value)
    
    st.markdown("</div>", unsafe_allow_html=True)

# ============================================================================
# 3. ANALYSIS & DATA SIMULATION FUNCTIONS
# ============================================================================

def run_analysis(params):
    """
    Core analysis function. Simulates comprehensive real estate analysis.
    Returns a structured dictionary with all results.
    """
    
    # Calculate base metrics
    annual_rent = params['monthly_rent'] * 12
    rental_yield = (annual_rent / params['purchase_price']) * 100 if params['purchase_price'] > 0 else 0
    
    # Property age factor
    current_year = 2025
    property_age = current_year - params['year_built']
    age_factor = max(0, 1 - (property_age / 100))  # Newer is better
    
    # Economic health score (0-1)
    economic_health = (
        (params['gdp_growth'] / 10) * 0.4 +
        (1 - params['unemployment_rate'] / 20) * 0.3 +
        (params['population_growth'] / 10) * 0.3
    )
    economic_health = np.clip(economic_health, 0, 1)
    
    # Location quality score (0-1)
    location_quality = (
        (params['school_proximity'] / 10) * 0.5 +
        ((11 - params['crime_density']) / 10) * 0.5
    )
    
    # Interest rate impact (higher rates = worse)
    rate_impact = 1 - (params['mortgage_rate'] / 20)
    
    # Calculate Predicted 5-Year ROI
    base_roi = 25  # Base appreciation
    roi_adjustment = (
        economic_health * 30 +
        location_quality * 20 +
        rate_impact * 15 +
        age_factor * 10 +
        (rental_yield / 10) * 5
    )
    predicted_roi = base_roi + roi_adjustment + np.random.uniform(-5, 5)
    predicted_roi = np.clip(predicted_roi, -20, 150)
    
    # Calculate Annual Yield
    appreciation_rate = (predicted_roi / 5)  # Annual appreciation
    annual_yield = rental_yield + appreciation_rate
    
    # Calculate Risk Score (1-10, lower is better)
    risk_factors = (
        (params['crime_density'] / 10) * 2.5 +
        ((20 - economic_health * 20) / 20) * 2.5 +
        (params['mortgage_rate'] / 20) * 2.0 +
        (property_age / 100) * 1.5 +
        ((10 - location_quality * 10) / 10) * 1.5
    )
    risk_score = np.clip(risk_factors, 1, 10)
    
    # Calculate AI Confidence (based on data completeness and consistency)
    confidence = 8.5 + np.random.uniform(-0.5, 1.5)
    confidence = np.clip(confidence, 7, 10)
    
    # Regional averages for comparison
    regional_avg_roi = 35 + np.random.uniform(-5, 5)
    regional_avg_yield = 6.5 + np.random.uniform(-1, 1)
    regional_avg_risk = 5.5 + np.random.uniform(-0.5, 0.5)
    
    # Determine recommendation
    if predicted_roi > 50 and risk_score < 5:
        recommendation = "Strong Buy"
    elif predicted_roi > 30 and risk_score < 6.5:
        recommendation = "Buy"
    elif predicted_roi > 15 or risk_score < 7.5:
        recommendation = "Hold"
    else:
        recommendation = "Avoid"
    
    # Generate summary
    summary = generate_summary(params, predicted_roi, annual_yield, risk_score, recommendation)
    
    # Create visualizations
    price_chart = create_price_forecast_chart(params['purchase_price'], predicted_roi)
    risk_chart = create_risk_radar_chart(params)
    yield_chart = create_yield_donut_chart(rental_yield, appreciation_rate)
    comparative_chart = create_comparative_chart(predicted_roi, annual_yield, regional_avg_roi, regional_avg_yield)
    
    # Location scores
    walkability = int(location_quality * 85 + np.random.uniform(0, 15))
    transit_score = int(location_quality * 75 + np.random.uniform(0, 25))
    location_summary = f"This property is in a {'highly desirable' if location_quality > 0.7 else 'moderate'} location with {'excellent' if walkability > 70 else 'good'} walkability."
    
    # Key drivers
    key_drivers = generate_key_drivers(params, economic_health, location_quality, rental_yield, rate_impact)
    
    # Compile results
    result = {
        'recommendation': recommendation,
        'summary': summary,
        'predicted_roi': predicted_roi,
        'annual_yield': annual_yield,
        'risk_score': risk_score,
        'ai_confidence': confidence,
        'roi_delta': predicted_roi - regional_avg_roi,
        'yield_delta': annual_yield - regional_avg_yield,
        'risk_delta': risk_score - regional_avg_risk,
        'price_chart': price_chart,
        'risk_chart': risk_chart,
        'yield_chart': yield_chart,
        'comparative_chart': comparative_chart,
        'walkability': walkability,
        'transit_score': transit_score,
        'location_summary': location_summary,
        'key_drivers': key_drivers
    }
    
    return result

def generate_summary(params, roi, yield_val, risk, recommendation):
    """Generate narrative summary based on analysis."""
    region = params['region']
    prop_type = params['property_type']
    
    summaries = {
        "Strong Buy": f"Exceptional opportunity detected! This {prop_type} in {region} demonstrates outstanding investment potential with a projected {roi:.1f}% ROI over 5 years. Market conditions are favorable, and risk factors are well-managed at {risk:.1f}/10. The property offers strong appreciation potential combined with solid rental yields.",
        
        "Buy": f"Solid investment opportunity identified. This {prop_type} in {region} shows promising returns with a {roi:.1f}% projected ROI. While risk factors at {risk:.1f}/10 require monitoring, the overall market fundamentals support a positive investment thesis. Expected annual yields of {yield_val:.2f}% provide good income generation.",
        
        "Hold": f"Moderate investment profile detected for this {prop_type} in {region}. The projected {roi:.1f}% ROI suggests stable but unspectacular returns. Risk levels at {risk:.1f}/10 indicate careful consideration is needed. This property may serve as a stable portfolio component but lacks exceptional growth catalysts.",
        
        "Avoid": f"Investment caution advised for this {prop_type} in {region}. Analysis reveals concerning risk factors at {risk:.1f}/10 with limited upside potential of {roi:.1f}% ROI. Market conditions and property characteristics suggest exploring alternative opportunities may yield better risk-adjusted returns."
    }
    
    return summaries.get(recommendation, "Analysis complete.")

def generate_key_drivers(params, economic_health, location_quality, rental_yield, rate_impact):
    """Generate top 5 key drivers with impact scores."""
    drivers = []
    
    # Economic conditions
    econ_impact = (economic_health - 0.5) * 20
    drivers.append({
        'name': 'Economic Conditions',
        'impact': econ_impact,
        'explanation': f"GDP growth of {params['gdp_growth']:.1f}% and {params['unemployment_rate']:.1f}% unemployment {'positively' if econ_impact > 0 else 'negatively'} influence market outlook."
    })
    
    # Location quality
    loc_impact = (location_quality - 0.5) * 15
    drivers.append({
        'name': 'Location Quality',
        'impact': loc_impact,
        'explanation': f"School proximity ({params['school_proximity']}/10) and crime rate ({params['crime_density']}/10) create {'attractive' if loc_impact > 0 else 'challenging'} neighborhood dynamics."
    })
    
    # Rental yield
    yield_impact = (rental_yield - 5) * 1.5
    drivers.append({
        'name': 'Rental Income Potential',
        'impact': yield_impact,
        'explanation': f"Monthly rent of ${params['monthly_rent']:,} generates {rental_yield:.2f}% yield, {'exceeding' if yield_impact > 0 else 'below'} market benchmarks."
    })
    
    # Interest rates
    rate_impact_score = (rate_impact - 0.5) * 12
    drivers.append({
        'name': 'Financing Costs',
        'impact': rate_impact_score,
        'explanation': f"Mortgage rate of {params['mortgage_rate']:.1f}% {'favorably' if rate_impact_score > 0 else 'adversely'} affects financing economics and cash flow."
    })
    
    # Property characteristics
    age = 2025 - params['year_built']
    age_impact = (50 - age) / 10 if age < 50 else -(age - 50) / 15
    drivers.append({
        'name': 'Property Characteristics',
        'impact': age_impact,
        'explanation': f"Built in {params['year_built']} ({age} years old), {params['bedrooms']}BR/{params['bathrooms']}BA, {params['property_size']:,} sqft - {'modern and desirable' if age < 30 else 'mature property requiring consideration'}."
    })
    
    # Sort by absolute impact
    drivers.sort(key=lambda x: abs(x['impact']), reverse=True)
    
    return drivers[:5]

# ============================================================================
# 4. CHARTING FUNCTIONS
# ============================================================================

def create_price_forecast_chart(purchase_price, roi_5yr):
    """Create property value forecast area chart."""
    
    # Historical data (5 years back)
    years_back = 5
    historical_dates = [datetime.now() - timedelta(days=365*i) for i in range(years_back, 0, -1)]
    
    # Simulate historical appreciation (3-5% annually)
    historical_values = [purchase_price]
    for i in range(1, years_back):
        annual_change = np.random.uniform(0.03, 0.05)
        historical_values.insert(0, historical_values[0] / (1 + annual_change))
    
    # Future projections (5 years forward)
    years_forward = 5
    future_dates = [datetime.now() + timedelta(days=365*i) for i in range(1, years_forward + 1)]
    
    annual_roi = roi_5yr / 100 / years_forward
    future_values = [purchase_price]
    for i in range(1, years_forward + 1):
        future_values.append(future_values[-1] * (1 + annual_roi))
    
    # Combine data
    all_dates = historical_dates + [datetime.now()] + future_dates
    all_values = historical_values + [purchase_price] + future_values[1:]
    
    # Create figure
    fig = go.Figure()
    
    # Historical area
    fig.add_trace(go.Scatter(
        x=historical_dates + [datetime.now()],
        y=historical_values + [purchase_price],
        fill='tozeroy',
        fillcolor='rgba(168, 85, 247, 0.3)',
        line=dict(color='#a855f7', width=3),
        name='Historical',
        mode='lines'
    ))
    
    # Future projection area
    fig.add_trace(go.Scatter(
        x=[datetime.now()] + future_dates,
        y=[purchase_price] + future_values[1:],
        fill='tozeroy',
        fillcolor='rgba(110, 231, 183, 0.3)',
        line=dict(color='#6ee7b7', width=3, dash='dash'),
        name='Projected',
        mode='lines'
    ))
    
    # Update layout
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Roboto', color='#d1d5db'),
        xaxis=dict(
            showgrid=True,
            gridcolor='rgba(255,255,255,0.1)',
            zeroline=False
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor='rgba(255,255,255,0.1)',
            zeroline=False,
            tickformat='$,.0f'
        ),
        hovermode='x unified',
        showlegend=True,
        legend=dict(
            orientation='h',
            yanchor='bottom',
            y=1.02,
            xanchor='right',
            x=1,
            bgcolor='rgba(20,20,20,0.8)'
        ),
        height=400,
        margin=dict(l=0, r=0, t=30, b=0)
    )
    
    return fig

def create_risk_radar_chart(params):
    """Create risk factor radar chart."""
    
    categories = [
        'Market Volatility',
        'Crime Rate',
        'Interest Rate Risk',
        'Property Age',
        'Economic Health',
        'Location Risk'
    ]
    
    # Calculate risk scores for each category (1-10)
    values = [
        min(10, params['mortgage_rate'] * 1.2 + np.random.uniform(0, 2)),  # Interest rate risk
        params['crime_density'],  # Crime rate
        max(1, 10 - params['gdp_growth'] + params['unemployment_rate'] * 0.5),  # Economic health
        min(10, (2025 - params['year_built']) / 15 + np.random.uniform(0, 2)),  # Property age
        max(1, 5 + np.random.uniform(-2, 2)),  # Market volatility
        max(1, (11 - params['school_proximity']) * 0.7 + params['crime_density'] * 0.3)  # Location risk
    ]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself',
        fillcolor='rgba(244, 63, 94, 0.3)',
        line=dict(color='#f43f5e', width=2),
        name='Risk Factors'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 10],
                showline=False,
                showticklabels=True,
                gridcolor='rgba(255,255,255,0.1)',
                tickfont=dict(color='#9ca3af', size=10)
            ),
            angularaxis=dict(
                gridcolor='rgba(255,255,255,0.1)',
                linecolor='rgba(255,255,255,0.2)'
            ),
            bgcolor='rgba(0,0,0,0)'
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Roboto', color='#d1d5db', size=11),
        showlegend=False,
        height=400,
        margin=dict(l=40, r=40, t=20, b=20)
    )
    
    return fig

def create_yield_donut_chart(rental_yield, appreciation_rate):
    """Create yield breakdown donut chart."""
    
    labels = ['Rental Income', 'Appreciation']
    values = [rental_yield, max(0, appreciation_rate)]
    colors = ['#a855f7', '#6ee7b7']
    
    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.6,
        marker=dict(colors=colors, line=dict(color='#0A0A0A', width=2)),
        textinfo='label+percent',
        textfont=dict(size=12, color='#ffffff', family='Roboto'),
        hovertemplate='<b>%{label}</b><br>%{value:.2f}%<br>%{percent}<extra></extra>'
    )])
    
    # Add center text
    fig.add_annotation(
        text=f"{rental_yield + appreciation_rate:.1f}%",
        x=0.5, y=0.5,
        font=dict(size=28, color='#a855f7', family='Orbitron', weight='bold'),
        showarrow=False
    )
    
    fig.add_annotation(
        text="Total Yield",
        x=0.5, y=0.4,
        font=dict(size=12, color='#9ca3af', family='Roboto'),
        showarrow=False
    )
    
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        showlegend=False,
        height=300,
        margin=dict(l=0, r=0, t=0, b=0)
    )
    
    return fig

def create_comparative_chart(your_roi, your_yield, avg_roi, avg_yield):
    """Create comparative bar chart."""
    
    categories = ['5-Year ROI (%)', 'Annual Yield (%)']
    your_values = [your_roi, your_yield]
    avg_values = [avg_roi, avg_yield]
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        name='Your Property',
        x=categories,
        y=your_values,
        marker=dict(
            color='#a855f7',
            line=dict(color='#8b5cf6', width=2)
        ),
        text=[f'{v:.1f}%' for v in your_values],
        textposition='outside',
        textfont=dict(color='#ffffff', size=14, family='Orbitron')
    ))
    
    fig.add_trace(go.Bar(
        name='Regional Average',
        x=categories,
        y=avg_values,
        marker=dict(
            color='#4b5563',
            line=dict(color='#6b7280', width=2)
        ),
        text=[f'{v:.1f}%' for v in avg_values],
        textposition='outside',
        textfont=dict(color='#9ca3af', size=14, family='Roboto')
    ))
    
    fig.update_layout(
        barmode='group',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Roboto', color='#d1d5db'),
        xaxis=dict(
            showgrid=False,
            showline=False,
            tickfont=dict(size=12)
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor='rgba(255,255,255,0.1)',
            showline=False,
            ticksuffix='%'
        ),
        legend=dict(
            orientation='h',
            yanchor='bottom',
            y=1.02,
            xanchor='right',
            x=1,
            bgcolor='rgba(20,20,20,0.8)'
        ),
        height=400,
        margin=dict(l=0, r=0, t=50, b=0),
        bargap=0.3
    )
    
    return fig

# ============================================================================
# 5. MAIN APP LOGIC
# ============================================================================

def main():
    """Main application entry point."""
    
    # Setup
    set_page_config()
    load_css()
    
    # Initialize session state
    if 'analysis_complete' not in st.session_state:
        st.session_state.analysis_complete = False
    if 'result' not in st.session_state:
        st.session_state.result = None
    
    # Sidebar
    params, analyze_button = display_sidebar()
    
    # Handle analysis trigger
    if analyze_button:
        with st.spinner("🔮 Engaging AI Matrix... Analyzing market data, risk factors, and yield projections..."):
            time.sleep(2)  # Simulate processing time
            st.session_state.result = run_analysis(params)
            st.session_state.analysis_complete = True
    
    # Main content area
    if st.session_state.analysis_complete and st.session_state.result:
        display_dashboard(st.session_state.result)
    else:
        display_welcome()
    
    # Footer
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("""
    <div style='text-align: center; color: #6b7280; padding: 20px; border-top: 1px solid #374151;'>
        <p style='font-size: 0.9rem;'>
            <strong style='color: #a855f7;'>EstateGauge</strong> | 
            Powered by Advanced AI Analytics | 
            © 2025 All Rights Reserved
        </p>
        <p style='font-size: 0.8rem; margin-top: 10px;'>
            <em>Disclaimer: This analysis is for informational purposes only and does not constitute financial advice. 
            Consult with qualified professionals before making investment decisions.</em>
        </p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================================
# RUN APPLICATION
# ============================================================================

if __name__ == "__main__":
    main()