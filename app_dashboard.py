import streamlit as st

def main() -> None:
    """Displays a simple sales dashboard with metrics and a bar chart."""
    st.title("Simple Sales Dashboard")
    st.write("A quick overview of our monthly sales performance.")
    
    months = ["January", "February", "March", "April"]
    
    sales = {
        "January": 1200,
        "February": 1500,
        "March": 900,
        "April": 2000
    }
    
    selected_month = st.selectbox("Select a month to view specific details:", months)
    
    # Display the selected month's data using the metric component
    st.metric(label=f"Sales Revenue for {selected_month}", value=f"${sales[selected_month]}")
    
    st.write("### Overall Sales Trend")
    # Displaying a bar chart using just the dictionary values cast to a list
    st.bar_chart(list(sales.values()))

if __name__ == "__main__":
    main()