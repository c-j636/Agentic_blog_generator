import streamlit as st
import requests

st.set_page_config(page_title="Blog Generator", page_icon="📝")

st.title("📝 AI Blog Generator")

# Input box for topic
topic = st.text_input("Enter a topic for your blog:")

if st.button("Generate Blog"):
    if topic.strip():
        with st.spinner("Generating blog..."):
            try:
                # Send POST request to your FastAPI app
                response = requests.post(
                    "http://127.0.0.1:8000/blogs",
                    json={"topic": topic}
                )
                if response.status_code == 200:
                    data = response.json()
                    st.subheader("Generated Blog")
                    st.write(data.get("data", "No blog generated."))
                else:
                    st.error(f"Error {response.status_code}: {response.text}")
            except Exception as e:
                st.error(f"Failed to connect to the API: {e}")
    else:
        st.warning("Please enter a topic first.")
