"""
Enhanced styling utilities for the Future-Charge Streamlit application
FIXED WHITE TEXT ISSUES - Improved color contrast, accessibility, and text positioning
"""

def get_status_card_class(status_level: str) -> str:
    """
    Return appropriate CSS class based on status level
    
    Args:
        status_level: 'high', 'medium', or 'low'
    
    Returns:
        CSS class name
    """
    status_classes = {
        'high': 'status-card-high',
        'medium': 'status-card-medium', 
        'low': 'status-card-low'
    }
    return status_classes.get(status_level.lower(), 'status-card-medium')

def create_metric_card(title: str, value: str, description: str = "") -> str:
    """
    Create HTML for a metric card with improved styling
    
    Args:
        title: Card title
        value: Main metric value
        description: Optional description text
    
    Returns:
        HTML string for the metric card
    """
    desc_html = f"<p>{description}</p>" if description else ""
    
    return f"""
    <div class="metric-card">
        <h3>{title}</h3>
        <h2>{value}</h2>
        {desc_html}
    </div>
    """

def create_feature_card(title: str, content: str, subtitle: str = "") -> str:
    """
    Create HTML for a feature card with enhanced styling
    
    Args:
        title: Card title
        content: Main content (can include HTML)
        subtitle: Optional subtitle
    
    Returns:
        HTML string for the feature card
    """
    subtitle_html = f"<h4>{subtitle}</h4>" if subtitle else ""
    
    return f"""
    <div class="feature-card">
        <h3>{title}</h3>
        {subtitle_html}
        <div>{content}</div>
    </div>
    """

def create_prediction_result(title: str, value: str, description: str = "") -> str:
    """
    Create HTML for a prediction result with enhanced styling
    
    Args:
        title: Result title
        value: Main prediction value
        description: Optional description
    
    Returns:
        HTML string for the prediction result
    """
    desc_html = f"<p>{description}</p>" if description else ""
    
    return f"""
    <div class="prediction-result">
        <h3>{title}</h3>
        <h2>{value}</h2>
        {desc_html}
    </div>
    """

def apply_dark_text_fix():
    """
    Apply additional CSS to ensure all text is properly visible
    """
    return """
    <style>
        /* Reset and base styles */
        html, body, [class^='st-'], [class*=' st-'] {
            color: #1a202c;
            background: #f8fafc;
            font-family: 'Segoe UI', 'Roboto', Arial, sans-serif;
        }
        
        /* Center all main content */
        .main, .block-container, .stApp {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }
        
        /* Card styles */
        .metric-card, .feature-card, .prediction-result {
            background: #fff;
            border-radius: 16px;
            box-shadow: 0 4px 24px rgba(16, 42, 67, 0.08);
            padding: 2rem 2.5rem;
            margin: 1.5rem auto;
            text-align: center;
            max-width: 400px;
            min-width: 260px;
        }
        .metric-card h2, .prediction-result h2 {
            color: #2563eb;
            font-size: 2.5rem;
            margin: 0.5rem 0 0.25rem 0;
            font-weight: 700;
        }
        .metric-card h3, .feature-card h3, .prediction-result h3 {
            color: #0f172a;
            font-size: 1.25rem;
            font-weight: 600;
            margin-bottom: 0.5rem;
        }
        .feature-card h4 {
            color: #64748b;
            font-size: 1rem;
            margin-bottom: 0.5rem;
        }
        .metric-card p, .feature-card p, .prediction-result p {
            color: #334155;
            font-size: 1rem;
            margin: 0.5rem 0 0 0;
        }
        
        /* Status card colors */
        .status-card-high {
            background: linear-gradient(90deg, #ef4444 60%, #f87171 100%);
            color: #fff;
        }
        .status-card-medium {
            background: linear-gradient(90deg, #facc15 60%, #fde047 100%);
            color: #1a202c;
        }
        .status-card-low {
            background: linear-gradient(90deg, #22d3ee 60%, #38bdf8 100%);
            color: #1a202c;
        }
        .status-card-high *, .status-card-high h2, .status-card-high h3 {
            color: #fff !important;
        }
        .status-card-medium *, .status-card-low *, .status-card-medium h2, .status-card-low h2 {
            color: #1a202c !important;
        }
        
        /* Dropdown and input styles */
        .stSelectbox, .stTextInput, .stNumberInput, .stRadio, .stSlider {
            margin: 1rem auto;
            width: 100%;
            max-width: 350px;
        }
        .stSelectbox label, .stTextInput label, .stNumberInput label, .stRadio label, .stSlider label {
            color: #0f172a !important;
            font-weight: 600 !important;
            font-size: 1rem;
        }
        .stSelectbox div[data-baseweb="select"] {
            background: #fff !important;
            border-radius: 8px !important;
            border: 1.5px solid #cbd5e1 !important;
            min-height: 44px;
            box-shadow: 0 2px 8px rgba(16, 42, 67, 0.04);
            overflow: visible !important;
            width: 100% !important;
            max-width: 100% !important;
        }
        .stSelectbox div[data-baseweb="select"] * {
            color: #0f172a !important;
            font-size: 1rem !important;
            white-space: normal !important;
            text-overflow: unset !important;
            overflow: visible !important;
        }
        .stSelectbox div[data-baseweb="select"] [aria-selected="true"] {
            background: #e0e7ef !important;
            color: #2563eb !important;
        }
        /* Dropdown menu fix */
        .stSelectbox .css-1wa3eu0-placeholder, .stSelectbox .css-1uccc91-singleValue {
            color: #334155 !important;
            white-space: normal !important;
            text-overflow: unset !important;
            overflow: visible !important;
            max-width: 100% !important;
        }
        /* Remove any remaining white text globally except in explicit card classes */
        body, [class^='st-'], [class*=' st-'] {
            color: #1a202c !important;
        }
        .metric-card *, .feature-card *, .prediction-result *, .status-card-high *, .status-card-medium *, .status-card-low * {
            color: inherit !important;
        }
        .status-card-high *, .status-card-high h2, .status-card-high h3 {
            color: #fff !important;
        }
        /* Input fields */
        input, select, textarea {
            color: #0f172a !important;
            background: #fff !important;
            border-radius: 6px !important;
            border: 1.5px solid #cbd5e1 !important;
            padding: 0.5rem 1rem !important;
            font-size: 1rem !important;
        }
        input:focus, select:focus, textarea:focus {
            border-color: #2563eb !important;
            outline: none !important;
        }
        /* Button styles */
        button, .stButton button {
            background: linear-gradient(90deg, #2563eb 60%, #38bdf8 100%);
            color: #fff !important;
            border: none;
            border-radius: 8px;
            padding: 0.75rem 2rem;
            font-size: 1.1rem;
            font-weight: 600;
            box-shadow: 0 2px 8px rgba(16, 42, 67, 0.08);
            transition: background 0.2s;
        }
        button:hover, .stButton button:hover {
            background: linear-gradient(90deg, #1d4ed8 60%, #0ea5e9 100%);
        }
        /* Responsive adjustments */
        @media (max-width: 600px) {
            .metric-card, .feature-card, .prediction-result {
                max-width: 98vw;
                padding: 1rem 0.5rem;
            }
            .stSelectbox, .stTextInput, .stNumberInput, .stRadio, .stSlider {
                max-width: 98vw;
            }
        }
    </style>
    """
