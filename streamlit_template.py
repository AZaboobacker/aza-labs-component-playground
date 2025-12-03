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


def demo_select_slider():
    choice = st.select_slider(
        "Select priority",
        options=["Low", "Medium", "High"],
        key="demo_select_slider",
    )
    st.caption(f"Selected: {choice}")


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


def demo_button():
    clicked = st.button("Click me", key="demo_button")
    if clicked:
        st.success("Button clicked!")


def demo_download_button():
    content = "Sample text file generated by Streamlit."
    st.download_button(
        "Download sample text",
        data=content,
        file_name="sample.txt",
        mime="text/plain",
        key="demo_download_button",
    )


def demo_date_time():
    col1, col2 = st.columns(2)
    with col1:
        date = st.date_input("Pick a date", key="demo_date")
    with col2:
        t = st.time_input("Pick a time", key="demo_time")
    st.caption(f"You picked: {date} at {t}")


def demo_color_picker():
    color = st.color_picker(
        "Pick a highlight color",
        value=AZA_CYAN,
        key="demo_color_picker",
    )
    st.caption(f"Selected color: {color}")


def demo_camera_input():
    img = st.camera_input("Take a snapshot", key="demo_camera_input")
    if img is not None:
        st.success("Captured an image from your camera.")


def demo_file_uploader():
    uploaded = st.file_uploader("Upload a file", key="demo_file_uploader")
    if uploaded is not None:
        st.success(f"Uploaded: {uploaded.name} ({uploaded.size} bytes)")


def demo_data_display():
    import pandas as pd

    df = pd.DataFrame({"A": [1, 2, 3], "B": [10, 20, 30]})
    st.dataframe(df, use_container_width=True)
    st.caption("This is `st.dataframe` with a small example DataFrame.")


def demo_table():
    import pandas as pd

    df = pd.DataFrame(
        {
            "Feature": ["Speed", "UX", "AI-ready"],
            "Score": [9, 9, 10],
        }
    )
    st.table(df)
    st.caption("Static table using `st.table`.")


def demo_metric():
    st.metric(label="Monthly revenue", value="$120K", delta="+8.5% vs last month")
    st.metric(label="Active users", value="3,240", delta="+210")


def demo_json():
    sample = {
        "name": "Aza-Labs",
        "category": "Demo",
        "components": 20,
        "tags": ["streamlit", "playground", "template"],
    }
    st.json(sample)


def demo_code_display():
    sample = "def hello():\n    print('Hello from Aza-Labs')"
    st.code(sample, language="python")


def demo_chart_line():
    import numpy as np
    import pandas as pd

    chart_data = pd.DataFrame(
        {
            "x": np.arange(0, 10),
            "y": np.random.randn(10).cumsum(),
        }
    )
    st.line_chart(chart_data.set_index("x"))
    st.caption("Simple cumulative line chart using `st.line_chart`.")


def demo_chart_bar():
    import pandas as pd

    df = pd.DataFrame(
        {
            "Category": ["A", "B", "C"],
            "Count": [10, 23, 7],
        }
    ).set_index("Category")
    st.bar_chart(df)
    st.caption("Bar chart using `st.bar_chart`.")


def demo_chart_area():
    import numpy as np
    import pandas as pd

    df = pd.DataFrame(
        {
            "x": range(20),
            "y": (np.random.rand(20) * 10).cumsum(),
        }
    ).set_index("x")
    st.area_chart(df)
    st.caption("Area chart using `st.area_chart`.")


def demo_map():
    import pandas as pd

    df = pd.DataFrame(
        {
            "lat": [40.7128, 37.7749],
            "lon": [-74.0060, -122.4194],
        }
    )
    st.map(df)
    st.caption("Map with two sample locations (NYC & SF).")


def demo_status_messages():
    st.success("Success: operation completed.")
    st.info("Info: this is some helpful context.")
    st.warning("Warning: double-check your configuration.")
    st.error("Error: something went wrong, but this is just a demo.")


def demo_progress_and_spinner():
    import time

    progress = st.progress(0, text="Processing...")
    for i in range(0, 101, 25):
        time.sleep(0.05)
        progress.progress(i, text=f"Processing... {i}%")
    st.success("Done! Progress bar finished.")


def demo_image():
    try:
        st.image(LOGO_PATH, width=140, caption="Aza-Labs brand logo")
    except Exception:
        st.info("Add `aza_labs.png` next to this script to preview your logo here.")


def demo_audio():
    # Sample remote audio; replace with your own asset if you prefer.
    st.audio(
        "https://www2.cs.uic.edu/~i101/SoundFiles/StarWars3.wav",
    )
    st.caption("Streaming a sample audio file from the web.")


def demo_video():
    # Sample remote video; replace with your own asset if needed.
    st.video(
        "https://sample-videos.com/video321/mp4/720/big_buck_bunny_720p_1mb.mp4",
    )
    st.caption("Sample video using `st.video`.")


def demo_expander():
    with st.expander("Click to expand advanced settings"):
        st.write("You can hide advanced options or long explanations in an expander.")
        st.checkbox("Mock advanced toggle", key="demo_expander_checkbox")


def demo_columns_and_tabs():
    col1, col2 = st.columns(2)
    with col1:
        st.write("Column 1 content")
        st.metric("Latency (ms)", 120)
    with col2:
        st.write("Column 2 content")
        st.metric("Throughput (req/s)", 540)

    tab1, tab2 = st.tabs(["Tab A", "Tab B"])
    with tab1:
        st.write("Content for Tab A.")
    with tab2:
        st.write("Content for Tab B.")


def demo_form():
    with st.form("demo_form"):
        name = st.text_input("Name", key="demo_form_name")
        email = st.text_input("Email", key="demo_form_email")
        agree = st.checkbox("I agree to the terms", key="demo_form_agree")
        submitted = st.form_submit_button("Submit")

    if submitted:
        st.success(f"Submitted name={name!r}, email={email!r}, agree={agree}")


# --------------#
# Plug & play registry
# --------------#
COMPONENTS = [
    # ---- Inputs ----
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
        "id": "select_slider",
        "name": "Select Slider",
        "category": "Inputs",
        "description": "Slider that selects from categorical options.",
        "tags": ["input", "slider", "categorical"],
        "demo_func": demo_select_slider,
        "code": """
choice = st.select_slider(
    "Select priority",
    options=["Low", "Medium", "High"],
)
st.caption(f"Selected: {choice}")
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
        "id": "button",
        "name": "Button",
        "category": "Inputs",
        "description": "Trigger actions with a simple click.",
        "tags": ["input", "action", "click"],
        "demo_func": demo_button,
        "code": """
if st.button("Click me"):
    st.success("Button clicked!")
""",
    },
    {
        "id": "download_button",
        "name": "Download Button",
        "category": "Inputs",
        "description": "Let users download data or files.",
        "tags": ["input", "download", "file"],
        "demo_func": demo_download_button,
        "code": """
content = "Sample text file generated by Streamlit."
st.download_button(
    "Download sample text",
    data=content,
    file_name="sample.txt",
    mime="text/plain",
)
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
        "id": "color_picker",
        "name": "Color Picker",
        "category": "Inputs",
        "description": "Pick a color value from a palette.",
        "tags": ["input", "color", "design"],
        "demo_func": demo_color_picker,
        "code": """
color = st.color_picker("Pick a highlight color", "#00C4E8")
st.caption(f"Selected color: {color}")
""",
    },
    {
        "id": "camera_input",
        "name": "Camera Input",
        "category": "Inputs",
        "description": "Capture a photo directly from the camera.",
        "tags": ["input", "image", "camera"],
        "demo_func": demo_camera_input,
        "code": """
img = st.camera_input("Take a snapshot")
if img is not None:
    st.success("Captured an image from your camera.")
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

    # ---- Display ----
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
        "id": "table",
        "name": "Static Table",
        "category": "Display",
        "description": "Static table layout for smaller datasets.",
        "tags": ["data", "table", "static"],
        "demo_func": demo_table,
        "code": """
import pandas as pd

df = pd.DataFrame(
    {
        "Feature": ["Speed", "UX", "AI-ready"],
        "Score": [9, 9, 10],
    }
)
st.table(df)
""",
    },
    {
        "id": "metric",
        "name": "Metric",
        "category": "Display",
        "description": "Display KPIs with a delta indicator.",
        "tags": ["display", "kpi", "metric"],
        "demo_func": demo_metric,
        "code": """
st.metric(label="Monthly revenue", value="$120K", delta="+8.5% vs last month")
st.metric(label="Active users", value="3,240", delta="+210")
""",
    },
    {
        "id": "json",
        "name": "JSON Viewer",
        "category": "Display",
        "description": "Pretty-print JSON data in a tree view.",
        "tags": ["display", "json", "debug"],
        "demo_func": demo_json,
        "code": """
sample = {
    "name": "Aza-Labs",
    "category": "Demo",
    "components": 20,
    "tags": ["streamlit", "playground", "template"],
}
st.json(sample)
""",
    },
    {
        "id": "code_display",
        "name": "Code Block",
        "category": "Display",
        "description": "Render syntax-highlighted code blocks.",
        "tags": ["display", "code", "dev"],
        "demo_func": demo_code_display,
        "code": """
sample = "def hello():\\n    print('Hello from Aza-Labs')"
st.code(sample, language="python")
""",
    },

    # ---- Charts & Maps ----
    {
        "id": "line_chart",
        "name": "Line Chart",
        "category": "Charts",
        "description": "Quick line chart from a pandas DataFrame.",
        "tags": ["chart", "visualization", "line"],
        "demo_func": demo_chart_line,
        "code": """
import numpy as np
import pandas as pd

chart_data = pd.DataFrame(
    {
        "x": np.arange(0, 10),
        "y": np.random.randn(10).cumsum(),
    }
)
st.line_chart(chart_data.set_index("x"))
""",
    },
    {
        "id": "bar_chart",
        "name": "Bar Chart",
        "category": "Charts",
        "description": "Bar chart from categorical data.",
        "tags": ["chart", "visualization", "bar"],
        "demo_func": demo_chart_bar,
        "code": """
import pandas as pd

df = pd.DataFrame(
    {
        "Category": ["A", "B", "C"],
        "Count": [10, 23, 7],
    }
).set_index("Category")
st.bar_chart(df)
""",
    },
    {
        "id": "area_chart",
        "name": "Area Chart",
        "category": "Charts",
        "description": "Filled line chart for trends over time.",
        "tags": ["chart", "visualization", "area"],
        "demo_func": demo_chart_area,
        "code": """
import numpy as np
import pandas as pd

df = pd.DataFrame(
    {
        "x": range(20),
        "y": (np.random.rand(20) * 10).cumsum(),
    }
).set_index("x")
st.area_chart(df)
""",
    },
    {
        "id": "map",
        "name": "Map",
        "category": "Charts",
        "description": "Plot points on a simple map.",
        "tags": ["map", "geo", "visualization"],
        "demo_func": demo_map,
        "code": """
import pandas as pd

df = pd.DataFrame(
    {
        "lat": [40.7128, 37.7749],
        "lon": [-74.0060, -122.4194],
    }
)
st.map(df)
""",
    },

    # ---- Status & Feedback ----
    {
        "id": "status_messages",
        "name": "Status Messages",
        "category": "Status & Feedback",
        "description": "Success, info, warning, and error messages.",
        "tags": ["status", "feedback", "alerts"],
        "demo_func": demo_status_messages,
        "code": """
st.success("Success: operation completed.")
st.info("Info: this is some helpful context.")
st.warning("Warning: double-check your configuration.")
st.error("Error: something went wrong, but this is just a demo.")
""",
    },
    {
        "id": "progress_spinner",
        "name": "Progress Bar",
        "category": "Status & Feedback",
        "description": "Indicate long-running operations.",
        "tags": ["status", "progress", "loading"],
        "demo_func": demo_progress_and_spinner,
        "code": """
import time

progress = st.progress(0, text="Processing...")
for i in range(0, 101, 25):
    time.sleep(0.05)
    progress.progress(i, text=f"Processing... {i}%")
st.success("Done! Progress bar finished.")
""",
    },

    # ---- Media ----
    {
        "id": "image",
        "name": "Image",
        "category": "Media",
        "description": "Display static images like logos or charts.",
        "tags": ["media", "image", "logo"],
        "demo_func": demo_image,
        "code": """
st.image("aza_labs.png", width=140, caption="Aza-Labs brand logo")
""",
    },
    {
        "id": "audio",
        "name": "Audio",
        "category": "Media",
        "description": "Play audio files or streams.",
        "tags": ["media", "audio", "sound"],
        "demo_func": demo_audio,
        "code": """
st.audio("https://www2.cs.uic.edu/~i101/SoundFiles/StarWars3.wav")
""",
    },
    {
        "id": "video",
        "name": "Video",
        "category": "Media",
        "description": "Embed and play video files or streams.",
        "tags": ["media", "video", "player"],
        "demo_func": demo_video,
        "code": """
st.video("https://sample-videos.com/video321/mp4/720/big_buck_bunny_720p_1mb.mp4")
""",
    },

    # ---- Layout & Forms ----
    {
        "id": "expander",
        "name": "Expander",
        "category": "Layout",
        "description": "Hide and reveal sections of content.",
        "tags": ["layout", "expander", "advanced"],
        "demo_func": demo_expander,
        "code": """
with st.expander("Click to expand advanced settings"):
    st.write("You can hide advanced options or long explanations in an expander.")
    st.checkbox("Mock advanced toggle")
""",
    },
    {
        "id": "columns_tabs",
        "name": "Columns & Tabs",
        "category": "Layout",
        "description": "Arrange content side-by-side and in tabs.",
        "tags": ["layout", "columns", "tabs"],
        "demo_func": demo_columns_and_tabs,
        "code": """
col1, col2 = st.columns(2)
with col1:
    st.write("Column 1 content")
with col2:
    st.write("Column 2 content")

tab1, tab2 = st.tabs(["Tab A", "Tab B"])
with tab1:
    st.write("Content for Tab A.")
with tab2:
    st.write("Content for Tab B.")
""",
    },
    {
        "id": "form",
        "name": "Form",
        "category": "Forms",
        "description": "Group multiple inputs into a single form submit.",
        "tags": ["form", "input", "submit"],
        "demo_func": demo_form,
        "code": """
with st.form("demo_form"):
    name = st.text_input("Name")
    email = st.text_input("Email")
    agree = st.checkbox("I agree to the terms")
    submitted = st.form_submit_button("Submit")

if submitted:
    st.success(f"Submitted name={name!r}, email={email!r}, agree={agree}")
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
            placeholder="Try: input, chart, table, file, layout…",
            key="search_query",
        )
        st.markdown("</div>", unsafe_allow_html=True)

with top_right:
    st.markdown(
        """
        **How to use this template**
        - 🔍 Search for a component  
        - 🧱 Click **Open demo** on a card  
        - 🧪 Scroll down to view in the **Demo** tab  
        - 📜 Copy code from the **View code** tab  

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
