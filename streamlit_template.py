import streamlit as st
from textwrap import dedent

# ----------------#
# Config & Assets #
# ----------------#

# Path to your logo file (put the PNG/JPG in the same folder as this script)
LOGO_PATH = "aza_labs.png"

st.set_page_config(
    page_title="Aza-Labs Component Playground",
    page_icon="🧩",
    layout="wide",
)

# Aza-Labs brand colors
AZA_BG = "#001529"
AZA_ORANGE = "#F58B02"
AZA_CYAN = "#00C4E8"
AZA_TEXT = "#F9FAFB"
AZA_MUTED = "#9CA3AF"

# --------------#
# Custom Styles #
# --------------#
CUSTOM_CSS = f"""
<style>
    .main {{
        background-color: {AZA_BG};
    }}
    .app-title {{
        font-size: 2.3rem;
        font-weight: 700;
        margin-bottom: 0.25rem;
        background: linear-gradient(120deg, {AZA_ORANGE}, {AZA_CYAN}, {AZA_TEXT});
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}
    .app-subtitle {{
        font-size: 0.95rem;
        color: {AZA_MUTED};
        margin-bottom: 1.5rem;
    }}
    .search-input label {{
        font-weight: 600 !important;
        color: {AZA_TEXT} !important;
    }}
    .search-input input {{
        border-radius: 999px !important;
        border: 1px solid rgba(148, 163, 184, 0.4) !important;
    }}
    .component-card {{
        border-radius: 1rem;
        padding: 0.9rem 1rem;
        margin-bottom: 1rem;
        background: radial-gradient(circle at top left, #0b1524, #000814);
        border: 1px solid rgba(148, 163, 184, 0.35);
        box-shadow: 0 14px 35px rgba(0, 0, 0, 0.8);
        transition: transform 0.12s ease-out,
                    box-shadow 0.12s ease-out,
                    border-color 0.12s ease-out,
                    background 0.12s ease-out;
    }}
    .component-card:hover {{
        transform: translateY(-3px);
        border-color: {AZA_ORANGE};
        box-shadow: 0 18px 45px rgba(0, 0, 0, 0.95);
        background: radial-gradient(circle at top left, #111827, #020617);
    }}
    .component-name {{
        font-size: 1rem;
        font-weight: 600;
        color: {AZA_TEXT};
        margin-bottom: 0.15rem;
    }}
    .component-category {{
        font-size: 0.75rem;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: {AZA_ORANGE};
        margin-bottom: 0.35rem;
    }}
    .component-description {{
        font-size: 0.8rem;
        color: {AZA_MUTED};
        margin-bottom: 0.45rem;
        min-height: 2.2rem;
    }}
    .tag-pill {{
        display: inline-flex;
        align-items: center;
        padding: 0.08rem 0.4rem;
        margin-right: 0.3rem;
        margin-bottom: 0.25rem;
        border-radius: 999px;
        background-color: rgba(15, 23, 42, 0.9);
        border: 1px solid rgba(55, 65, 81, 0.9);
        font-size: 0.7rem;
        color: {AZA_MUTED};
    }}
    .tag-dot {{
        width: 6px;
        height: 6px;
        border-radius: 999px;
        background: {AZA_CYAN};
        margin-right: 0.25rem;
    }}
    .demo-panel {{
        border-radius: 1rem;
        padding: 1rem 1.25rem;
        background: radial-gradient(circle at top left, #020617, #000814);
        border: 1px solid rgba(148, 163, 184, 0.35);
        margin-top: 0.75rem;
    }}
    .demo-panel h3 {{
        font-size: 1.15rem;
        font-weight: 600;
        color: {AZA_TEXT};
        margin-bottom: 0.25rem;
    }}
    .demo-panel-subtitle {{
        font-size: 0.85rem;
        color: {AZA_MUTED};
        margin-bottom: 0.75rem;
    }}
    /* Footer */
    .aza-footer {{
        margin-top: 2rem;
        padding: 1rem 0 0.5rem 0;
        border-top: 1px solid rgba(148, 163, 184, 0.3);
    }}
    .aza-footer-text {{
        font-size: 0.85rem;
        color: {AZA_MUTED};
    }}
    .aza-footer-highlight {{
        color: {AZA_CYAN};
        font-weight: 600;
    }}
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# --------------#
# Component Demos
# --------------#

def demo_text_input():
    value = st.text_input("Enter some text", key="demo_text_input")
    st.caption(f"Current value: {value!r}")


def demo_text_area():
    value = st.text_area("Enter a longer description", key="demo_text_area")
    st.caption(f"Length: {len(value)} characters")


def demo_number_input():
    number = st.number_input(
        "Pick a number", min_value=0, max_value=100, value=10, key="demo_number_input"
    )
    st.caption(f"Current value: {number}")


def demo_slider():
    x = st.slider("Select a value", 0, 100, 25, key="demo_slider")
    st.caption(f"Current value: {x}")


def demo_selectbox():
    choice = st.selectbox(
        "Choose an option", ["Option A", "Option B", "Option C"], key="demo_selectbox"
    )
    st.caption(f"You selected: {choice}")


def demo_multiselect():
    choices = st.multiselect(
        "Select multiple items",
        ["Apple", "Banana", "Cherry", "Durian"],
        key="demo_multiselect",
    )
    st.caption(f"You selected: {choices}")


def demo_checkbox():
    checked = st.checkbox("Enable advanced mode?", key="demo_checkbox")
    st.caption(f"Checked: {checked}")


def demo_radio():
    value = st.radio(
        "Select a format",
        ["JSON", "CSV", "Parquet"],
        key="demo_radio",
        horizontal=True,
    )
    st.caption(f"Selected format: {value}")


def demo_date_time():
    col1, col2 = st.columns(2)
    with col1:
        date = st.date_input("Pick a date", key="demo_date")
    with col2:
        t = st.time_input("Pick a time", key="demo_time")
    st.caption(f"You picked: {date} at {t}")


def demo_file_uploader():
    uploaded = st.file_uploader("Upload a file", key="demo_file_uploader")
    if uploaded is not None:
        st.success(f"Uploaded: {uploaded.name} ({uploaded.size} bytes)")


def demo_data_display():
    import pandas as pd

    df = pd.DataFrame({"A": [1, 2, 3], "B": [10, 20, 30]})
    st.dataframe(df, use_container_width=True)
    st.caption("This is `st.dataframe` with a small example DataFrame.")


def demo_chart():
    import numpy as np
    import pandas as pd

    chart_data = pd.DataFrame(
        {
            "x": np.arange(0, 10),
            "y": np.random.randn(10).cumsum(),
        }
    )
    st.line_chart(chart_data.set_index("x"))
    st.caption("Simple cumulative line chart.")


# --------------#
# Plug & play registry
# --------------#
COMPONENTS = [
    {
        "id": "text_input",
        "name": "Text Input",
        "category": "Inputs",
        "description": "Single-line text field for short strings.",
        "tags": ["input", "text", "string"],
        "demo_func": demo_text_input,
        "code": """
value = st.text_input("Enter some text")
st.caption(f"Current value: {value!r}")
""",
    },
    {
        "id": "text_area",
        "name": "Text Area",
        "category": "Inputs",
        "description": "Multi-line text box for longer content.",
        "tags": ["input", "text", "multiline"],
        "demo_func": demo_text_area,
        "code": """
value = st.text_area("Enter a longer description")
st.caption(f"Length: {len(value)} characters")
""",
    },
    {
        "id": "number_input",
        "name": "Number Input",
        "category": "Inputs",
        "description": "Numeric input field with optional range & step.",
        "tags": ["input", "number", "integer"],
        "demo_func": demo_number_input,
        "code": """
number = st.number_input("Pick a number", min_value=0, max_value=100, value=10)
st.caption(f"Current value: {number}")
""",
    },
    {
        "id": "slider",
        "name": "Slider",
        "category": "Inputs",
        "description": "Drag a slider to select a numeric value.",
        "tags": ["input", "number", "range"],
        "demo_func": demo_slider,
        "code": """
x = st.slider("Select a value", 0, 100, 25)
st.caption(f"Current value: {x}")
""",
    },
    {
        "id": "selectbox",
        "name": "Selectbox",
        "category": "Inputs",
        "description": "Dropdown list for selecting a single option.",
        "tags": ["input", "dropdown", "choices"],
        "demo_func": demo_selectbox,
        "code": """
choice = st.selectbox("Choose an option", ["Option A", "Option B", "Option C"])
st.caption(f"You selected: {choice}")
""",
    },
    {
        "id": "multiselect",
        "name": "Multiselect",
        "category": "Inputs",
        "description": "Select multiple options from a list.",
        "tags": ["input", "multi", "choices"],
        "demo_func": demo_multiselect,
        "code": """
choices = st.multiselect(
    "Select multiple items",
    ["Apple", "Banana", "Cherry", "Durian"]
)
st.caption(f"You selected: {choices}")
""",
    },
    {
        "id": "checkbox",
        "name": "Checkbox",
        "category": "Inputs",
        "description": "Toggle a boolean value on or off.",
        "tags": ["input", "boolean", "toggle"],
        "demo_func": demo_checkbox,
        "code": """
checked = st.checkbox("Enable advanced mode?")
st.caption(f"Checked: {checked}")
""",
    },
    {
        "id": "radio",
        "name": "Radio Buttons",
        "category": "Inputs",
        "description": "Choose exactly one option from a small set.",
        "tags": ["input", "choice", "single"],
        "demo_func": demo_radio,
        "code": """
value = st.radio(
    "Select a format",
    ["JSON", "CSV", "Parquet"],
    horizontal=True
)
st.caption(f"Selected format: {value}")
""",
    },
    {
        "id": "date_time",
        "name": "Date & Time Input",
        "category": "Inputs",
        "description": "Pick a combo of date and time.",
        "tags": ["input", "datetime", "date", "time"],
        "demo_func": demo_date_time,
        "code": """
col1, col2 = st.columns(2)
with col1:
    date = st.date_input("Pick a date")
with col2:
    t = st.time_input("Pick a time")
st.caption(f"You picked: {date} at {t}")
""",
    },
    {
        "id": "file_uploader",
        "name": "File Uploader",
        "category": "Inputs",
        "description": "Upload files from your local machine.",
        "tags": ["input", "file", "upload"],
        "demo_func": demo_file_uploader,
        "code": """
uploaded = st.file_uploader("Upload a file")
if uploaded is not None:
    st.success(f"Uploaded: {uploaded.name} ({uploaded.size} bytes)")
""",
    },
    {
        "id": "dataframe",
        "name": "Dataframe Display",
        "category": "Display",
        "description": "Interactive table view for tabular data.",
        "tags": ["data", "table", "pandas"],
        "demo_func": demo_data_display,
        "code": """
import pandas as pd

df = pd.DataFrame({"A": [1, 2, 3], "B": [10, 20, 30]})
st.dataframe(df, use_container_width=True)
""",
    },
    {
        "id": "line_chart",
        "name": "Line Chart",
        "category": "Charts",
        "description": "Quick line chart from a pandas DataFrame.",
        "tags": ["chart", "visualization", "line"],
        "demo_func": demo_chart,
        "code": """
import numpy as np
import pandas as pd

chart_data = pd.DataFrame(
    {{
        "x": np.arange(0, 10),
        "y": np.random.randn(10).cumsum(),
    }}
)
st.line_chart(chart_data.set_index("x"))
""",
    },
]


# --------------#
# Helpers       #
# --------------#
def get_filtered_components(query: str):
    if not query:
        return COMPONENTS
    q = query.lower().strip()
    filtered = []
    for comp in COMPONENTS:
        haystack = " ".join(
            [
                comp["name"],
                comp["category"],
                comp["description"],
                " ".join(comp["tags"]),
            ]
        ).lower()
        if q in haystack:
            filtered.append(comp)
    return filtered


if "selected_component_id" not in st.session_state:
    st.session_state["selected_component_id"] = None

# --------------#
# Layout        #
# --------------#

st.markdown('<div class="app-title">Aza-Labs Component Playground</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="app-subtitle">'
    "Explore Streamlit building blocks. Click a card to open a live demo and see copy-paste ready code. "
    "Use this as a plug-and-play template when designing new Aza-Labs apps."
    "</div>",
    unsafe_allow_html=True,
)

# Top row: search + helper text
top_left, top_right = st.columns([2.5, 1.5])

with top_left:
    with st.container():
        st.markdown('<div class="search-input">', unsafe_allow_html=True)
        search_query = st.text_input(
            "Search components",
            placeholder="Try: input, chart, table, file…",
            key="search_query",
        )
        st.markdown("</div>", unsafe_allow_html=True)

with top_right:
    st.markdown(
        """
        **How to use this template**
        - 🔍 Search for a component  
        - 🧱 Click **Open demo** on a card  
        - 🧪 Try it in the **Demo** tab  
        - 📜 Copy code from the **View code** tab  

        To extend this library, just add a new entry to the `COMPONENTS` list.
        """,
    )

filtered_components = get_filtered_components(search_query)

# Cards grid
cols = st.columns(3)

for idx, comp in enumerate(filtered_components):
    col = cols[idx % 3]
    with col:
        tags_html = "".join(
            f'<span class="tag-pill"><span class="tag-dot"></span>{tag}</span>'
            for tag in comp["tags"]
        )
        card_html = f"""
        <div class="component-card">
            <div class="component-category">{comp["category"]}</div>
            <div class="component-name">{comp["name"]}</div>
            <div class="component-description">{comp["description"]}</div>
            <div>{tags_html}</div>
        </div>
        """
        st.markdown(card_html, unsafe_allow_html=True)
        open_clicked = st.button(
            "Open demo →",
            key=f"open_{comp['id']}",
            use_container_width=True,
        )
        if open_clicked:
            st.session_state["selected_component_id"] = comp["id"]

# Demo / Code panel
selected_id = st.session_state.get("selected_component_id")
selected = next((c for c in COMPONENTS if c["id"] == selected_id), None) if selected_id else None

if selected:
    st.markdown("---")
    with st.container():
        st.markdown('<div class="demo-panel">', unsafe_allow_html=True)
        st.markdown(f"<h3>{selected['name']}</h3>", unsafe_allow_html=True)
        st.markdown(
            f'<div class="demo-panel-subtitle">{selected["description"]}</div>',
            unsafe_allow_html=True,
        )

        demo_tab, code_tab = st.tabs(["🔧 Demo", "📜 View code"])

        with demo_tab:
            selected["demo_func"]()

        with code_tab:
            st.code(dedent(selected["code"]).strip(), language="python")

        st.markdown("</div>", unsafe_allow_html=True)

# --------------#
# Footer        #
# --------------#

st.markdown('<div class="aza-footer">', unsafe_allow_html=True)
footer_left, footer_right = st.columns([3, 1])

with footer_left:
    st.markdown(
        """
        <div class="aza-footer-text">
            Built at <span class="aza-footer-highlight">Aza-Labs</span>.  
            Experiment, remix, and turn these components into real apps.
        </div>
        """,
        unsafe_allow_html=True,
    )

with footer_right:
    try:
        st.image(LOGO_PATH, width=70)
    except Exception:
        st.caption("Add your logo file to show it here →")

st.markdown("</div>", unsafe_allow_html=True)
