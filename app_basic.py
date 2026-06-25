import streamlit as st

def main() -> None:
    """Runs the basic Streamlit greeting application."""
    st.title("Welcome to Streamlit!")
    
    name = st.text_input("Enter your name:")
    
    # The button returns True only when it is clicked
    if st.button("Greet Me"):
        if name:
            st.write(f"Hello, {name}!")
        else:
            st.write("Hello, there! Please enter a name above.")

if __name__ == "__main__":
    main()