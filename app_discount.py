import streamlit as st

def calculate_discount(price: float, discount: int) -> float:
    """Calculates the final price after applying a percentage discount."""
    discount_amount = (price * discount) / 100
    return price - discount_amount

def main() -> None:
    """Runs the price calculator app with a slider and summary table."""
    st.title("Price Calculator")
    
    original_price = st.number_input("Enter product price:", min_value=0.0, step=1.0)
    discount_percentage = st.slider("Select discount percentage:", min_value=0, max_value=50, value=10)
    
    if st.button("Calculate Price"):
        final_price = calculate_discount(original_price, discount_percentage)
        st.success(f"The final discounted price is ${final_price}")
        
        # Extra (optional): Show comparison in a small table using a simple list of lists
        st.write("### Discount Summary")
        table_data = [
            ["Original Price", f"${original_price}"],
            ["Discount Applied", f"{discount_percentage}%"],
            ["Final Price", f"${final_price}"]
        ]
        st.table(table_data)

if __name__ == "__main__":
    main()