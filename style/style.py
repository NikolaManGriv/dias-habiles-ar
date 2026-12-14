from typing import Final

STYLE: Final = f"""
    .block-container, [data-testid="stMainBlockContainer"] {{
        padding-top: 1.5rem;
    }}
    header[data-testid="stHeader"] {{
        background: transparent;
    }}
    .stButton > button {{
        background-color: #8b5a2b;
        color: white;
        border: none;
    }}
    .stButton > button:hover {{
        background-color: #a0522d;
        color: white;
    }}
    [data-testid="stDateInput"] svg,
    [data-testid="stNumberInput"] button svg,
    [data-baseweb="select"] svg {{
        fill: #FFFFFF;
    }}
    [data-baseweb="select"]:hover svg {{
        fill: #8b5a2b;
    }}
    [data-testid="stNumberInput"] button:hover {{
        background-color: #8b5a2b;
    }}
    [data-testid="stSelectbox"]:hover svg{{
        color: #8b5a2b;
        fill: #8b5a2b;
    }}
"""
