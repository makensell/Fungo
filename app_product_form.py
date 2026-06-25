import streamlit as st

def main() -> None:
    """Runs a product entry form using the Streamlit sidebar."""
    st.title("Inventory Manager")
    st.write("Please use the sidebar on the left to add a new product to the system.")
    
    # Sidebar components
    st.sidebar.header("Add New Product")
    prod_name = st.sidebar.text_input("Product Name:")
    category = st.sidebar.selectbox("Category:", ["Electronics", "Clothing", "Home & Garden", "Books", "Toys"])
    price = st.sidebar.number_input("Price:", min_value=0.0, step=0.50)
    
    if st.sidebar.button("Add Product"):
        # This displays in the main area, not the sidebar
        st.success(f"Successfully added '{prod_name}' to the catalog!")
        
        st.write("### Product Details")
        st.write(f"**Name:** {prod_name}")
        st.write(f"**Category:** {category}")
        st.write(f"**Price:** ${price}")

if __name__ == "__main__":
    main()