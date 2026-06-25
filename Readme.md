# Assignment 8: Streamlit (Basic App Building)

## About This Project
This assignment was my first step into building web applications. Instead of running Python scripts entirely in the terminal, I used the Streamlit library to build interactive user interfaces. I focused on connecting basic widgets (like text inputs, sliders, and buttons) to Python logic without getting bogged down in complex backend databases or APIs.

I maintained the practice of using `def main() -> None:` with type hints and docstrings to keep the code organized, even though Streamlit apps are often written as flat scripts.

## What I Learned
It's amazing how quickly Streamlit turns basic Python variables into visual components. I learned how to use `st.sidebar` to split the UI layout, and how `st.metric` and `st.bar_chart` can instantly create a dashboard feel using just a simple dictionary of data.

## What Challenged Me
The biggest shift in my thinking was understanding how Streamlit runs the code. I realized that every time I click a button or move a slider, Streamlit essentially reruns the entire Python script from top to bottom to update the screen. It took a minute to wrap my head around that execution flow compared to the standard `while True` loops I used in previous terminal apps!

## Files Included
* `app_basic.py` - A simple greeting app using text input and a button.
* `app_discount.py` - A calculator using a slider and displaying output in a clean table.
* `app_product_form.py` - Demonstrates how to separate inputs into a sidebar while keeping outputs in the main viewing area.
* `app_dashboard.py` - A mini sales dashboard showing how to display data visually through metrics and bar charts.

## How to Run
Because these are web apps, they cannot be run with the standard `python` command. 
1. Open your terminal and navigate to this folder.
2. Run the command: `streamlit run app_basic.py` (replace with whichever file you want to view).
3. The app will open automatically in your web browser!

Submitted by: Mohit Kumar