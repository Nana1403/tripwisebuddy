import streamlit as st
from agent import answer_travel_question, build_ai_plan
from models import TravelPreferences
from tools import TRAVEL_WEBSITES


st.set_page_config(page_title="TripWiseBuddy Agent", page_icon="🌍", layout="wide")


INTEREST_OPTIONS = ["beaches", "nature", "history", "food", "adventure", "culture", "city life", "shopping"]
REGION_OPTIONS = ["Anywhere", "Africa", "Asia", "Europe", "North America", "Central America", "South America"]
STYLE_OPTIONS = ["Backpacker", "Budget comfort", "Family friendly", "Slow travel", "Adventure focused"]


def show_budget_breakdown(plan):
    budget = plan.budget
    st.subheader("Estimated Budget")
    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("Stay", f"${budget.accommodation:,}")
    col2.metric("Food", f"${budget.food:,}")
    col3.metric("Transport", f"${budget.transportation:,}")
    col4.metric("Activities", f"${budget.activities:,}")
    col5.metric("Buffer", f"${budget.buffer:,}")


def show_destinations(plan):
    st.subheader("Recommended Destinations")
    for destination in plan.destinations:
        with st.container(border=True):
            st.markdown(f"### {destination.city}, {destination.country}")
            st.write(destination.why_it_fits)
            st.write(f"Estimated daily cost: **${destination.estimated_daily_cost}**")
            st.caption("Best for: " + ", ".join(destination.best_for))


def show_itinerary(plan):
    st.subheader("Trip Itinerary")
    for day in plan.itinerary:
        with st.expander(f"Day {day.day}: {day.title}", expanded=day.day == 1):
            st.write(f"**Morning:** {day.morning}")
            st.write(f"**Afternoon:** {day.afternoon}")
            st.write(f"**Evening:** {day.evening}")
            st.write(f"Estimated day cost: **${day.estimated_cost}**")


def show_resources(plan):
    st.subheader("Travel Resources")
    for category, websites in TRAVEL_WEBSITES.items():
        st.write(f"**{category}**")
        for website in websites:
            st.link_button(website.replace("https://www.", "").replace("https://", ""), website)

    st.write("**Plan-specific search links**")
    for website in plan.useful_websites:
        if website.startswith("http"):
            st.link_button(website, website)


st.title("TripWiseBuddy Agent ✈️")
st.write("Find budget-friendly destinations, build a simple itinerary, and collect useful travel resources.")

with st.sidebar:
    st.header("Travel Preferences")
    home_city = st.text_input("Starting city", placeholder="New York")
    budget_usd = st.number_input("Total budget in USD", min_value=100, max_value=20000, value=1200, step=100)
    trip_days = st.slider("Trip length", min_value=2, max_value=30, value=7)
    travelers = st.number_input("Travelers", min_value=1, max_value=10, value=1)
    region = st.selectbox("Preferred region", REGION_OPTIONS)
    travel_style = st.selectbox("Travel style", STYLE_OPTIONS)
    interests = st.multiselect("Interests", INTEREST_OPTIONS, default=["food", "history"])
    generate_plan = st.button("Generate Travel Plan", type="primary", use_container_width=True)


if "preferences" not in st.session_state:
    st.session_state.preferences = None

if "plan" not in st.session_state:
    st.session_state.plan = None

if generate_plan:
    preferences = TravelPreferences(
        home_city=home_city,
        budget_usd=budget_usd,
        trip_days=trip_days,
        travel_style=travel_style,
        interests=interests,
        region=region,
        travelers=travelers,
    )
    st.session_state.preferences = preferences
    with st.spinner("Planning an affordable trip..."):
        st.session_state.plan = build_ai_plan(preferences)


if st.session_state.plan:
    plan = st.session_state.plan
    st.success(plan.summary)
    if plan.notes:
        st.info(plan.notes)

    show_budget_breakdown(plan)

    left_column, right_column = st.columns([1, 1])
    with left_column:
        show_destinations(plan)
        st.subheader("Money-Saving Tips")
        for tip in plan.money_saving_tips:
            st.write(f"- {tip}")

    with right_column:
        show_itinerary(plan)

    show_resources(plan)
else:
    st.info("Choose your preferences in the sidebar and generate a travel plan.")


st.divider()
st.subheader("Ask a Travel Question")
question = st.text_input("Question", placeholder="What is the cheapest month to visit Lisbon?")
if st.button("Ask Agent"):
    if question.strip():
        with st.spinner("Thinking..."):
            answer = answer_travel_question(question, st.session_state.preferences)
        st.write(answer)    
    else:
        st.warning("Please enter a travel question.")

