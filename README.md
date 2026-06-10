# ✈️ TripWise Buddy Planner Agent 

## 📌 Overview
A beginner-friendly AI travel planner built with Python, Streamlit, Pydantic, and the OpenAI API. The app helps users discover affordable destinations, estimate trip costs, generate simple itineraries, and collect useful travel websites for flights, hotels, transportation, guides, and insurance.

---

## 🎯 Features
- Budget-friendly destination recommendations
- Interest-based matching for beaches, nature, history, food, adventure, culture, city life, and shopping
- Simple day-by-day itinerary generation
- Estimated budget breakdown for accommodation, food, transportation, activities, and buffer money
- Money-saving travel tips
- Useful travel websites and destination search links
- Conversational travel Q&A powered by OpenAI when an API key is available
- Local fallback recommendations when no API key is configured

---

## 🛠 Tech Stack
- Python
- Streamlit
- Pydantic
- OpenAI API
- python-dotenv

---

## 🧠 How It Works
1. The user enters travel preferences in the sidebar.
2. Pydantic validates the input data.
3. The planner ranks affordable destinations using budget, region, and interests.
4. If an OpenAI API key is available, the app asks the model to generate a personalized travel plan.
5. If no API key is available, the app uses beginner-friendly fallback data.


## 📸 Demo

<img src="images/demo.gif" width="600"/>

<p><em> Live Demo</em></p>

## Future Improvements
- Flight price tracking
- Hotel comparison feature
- Weather forecasting
- Currency conversion
- Travel checklist generator
- PDF itinerary export
- Multi-country trip planning
- Interactive maps
- User accounts and saved trips


## ⚙️ Installation
```bash
git clone https://github.com/Nana1403/tripwisebuddy.git
cd tripwisebuddy

1. Create and activate virtual environment:
    python -m venv .venv
    source .venv/bin/activate 

2. Install dependencies:
    pip install -r requirements.txt

3. How to Run
    streamlit run app.py

## 📄 License
This project is licensed under the MIT License.