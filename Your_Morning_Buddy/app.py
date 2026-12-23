import re
import streamlit as st
import streamlit.components.v1 as components
from thought_generator import Image_generator, Thought_generator
from weather import Get_weather
from news import Get_News

# Page config
st.set_page_config(page_title="Your Morning Buddy", page_icon="☀️")

# Main header
st.header("Your Morning Buddy")

# Sidebar navigation
st.sidebar.title("Menu")
page = st.sidebar.radio(
    "Go to",
    ["Home", "City's Weather", "News by Interest"],
)

# Page content
if page == "Home":
    st.write("Welcome to Your Morning Buddy! Start your day with an inspiring thought.")

    if st.button("Generate Morning Thought"):
        with st.spinner("Generating your morning thought..."):
            thought = Thought_generator()
        st.write(thought)

        with st.spinner("Generating matching image..."):
            try:
                image = Image_generator(thought)
                st.image(image, use_container_width=True)
            except Exception as exc:
                st.warning(f"Image service is temporarily unavailable. Please try again in a moment.\n\nDetails: {exc}")

elif page == "City's Weather":
    st.subheader("City's Weather")
    city = st.selectbox("Select your city", ["Mumbai", "Delhi", "Bangalore", "Kolkata", "Chennai", "Hyderabad","Pune","Surat","Ahmedabad","Varanasi"])
    if st.button("Get Weather"):
        if city:
            st.write(f"Weather details for **{city}** will appear here.")
            weather = Get_weather(city)
            st.write(weather)
        else:
            st.warning("Please enter a city name.")

elif page == "News by Interest":
    st.subheader("News by Interest")
    preset_topic = st.selectbox(
        "Choose a topic",
        ["Technology", "AI", "Business", "Sports", "Science", "Health", "Entertainment"],
    )
    custom_topic = st.text_input("Or enter a custom interest (optional)")
    interest = custom_topic.strip() if custom_topic.strip() else preset_topic

    if st.button("Get News"):
        with st.spinner(f"Fetching latest news for **{interest}**..."):
            try:
                news_html = Get_News(interest)
                # Extract HTML if Gemini wrapped it in ```html ... ``` fences
                match = re.search(r"```(?:html)?\s*(.*?)\s*```", news_html, re.DOTALL)
                if match:
                    news_html = match.group(1)
                components.html(news_html, height=700, scrolling=True)
            except Exception as exc:
                st.error(f"Could not fetch news right now.\n\nDetails: {exc}")

