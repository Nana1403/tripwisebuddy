from __future__ import annotations
import json
import os
from dotenv import load_dotenv
from openai import OpenAI
from models import ItineraryDay, TravelPlan, TravelPreferences
from tools import create_search_links, estimate_budget, format_website_list, recommend_destinations


load_dotenv()

OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")


def _fallback_itinerary(destination: str, days: int, daily_cost: int) -> list[ItineraryDay]:
    itinerary = []
    for day in range(1, days + 1):
        itinerary.append(
            ItineraryDay(
                day=day,
                title=f"Explore {destination}",
                morning="Start with a free walking route, local market, or low-cost museum.",
                afternoon="Visit a major landmark, scenic neighborhood, beach, park, or cultural site.",
                evening="Eat at a casual local restaurant and enjoy a public square, viewpoint, or night market.",
                estimated_cost=daily_cost,
            )
        )
    return itinerary


def build_fallback_plan(preferences: TravelPreferences) -> TravelPlan:
    destinations = recommend_destinations(preferences)
    top_destination = destinations[0]
    destination_name = f"{top_destination.city}, {top_destination.country}"
    websites = format_website_list() + create_search_links(destination_name)

    return TravelPlan(
        summary=(
            f"Based on a ${preferences.budget_usd:,} budget for {preferences.trip_days} days, "
            f"{destination_name} is a strong affordable match for your interests."
        ),
        destinations=destinations,
        itinerary=_fallback_itinerary(
            destination_name,
            preferences.trip_days,
            top_destination.estimated_daily_cost,
        ),
        budget=estimate_budget(preferences),
        money_saving_tips=[
            "Travel outside peak holiday periods when possible.",
            "Compare hostels, guesthouses, and apartments before booking.",
            "Use public transportation and walkable neighborhoods.",
            "Eat where locals eat instead of staying near tourist-only areas.",
            "Book major activities early, but leave flexible time for free attractions.",
        ],
        useful_websites=websites,
        notes="This plan uses built-in sample data. Add an OpenAI API key for more personalized AI-generated details.",
    )


def build_ai_plan(preferences: TravelPreferences) -> TravelPlan:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return build_fallback_plan(preferences)

    fallback_plan = build_fallback_plan(preferences)
    client = OpenAI(api_key=api_key)

    prompt = f"""
        Create an affordable travel plan using this user profile:
        {preferences.model_dump_json(indent=2)}

        Use these starter recommendations as inspiration:
        {fallback_plan.model_dump_json(indent=2)}

        Return only valid JSON that matches this schema:
        {json.dumps(TravelPlan.model_json_schema(), indent=2)}

        """

    try:
        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "You are a practical budget travel planner. Keep suggestions specific, realistic, and beginner friendly.",
                },
                {"role": "user", "content": prompt},
            ],
            response_format={"type": "json_object"},
            temperature=0.7,
        )
        content = response.choices[0].message.content or "{}"
        return TravelPlan.model_validate_json(content)
    
    except Exception as error:
        plan = build_fallback_plan(preferences)
        plan.notes = f"OpenAI plan generation failed, so a local fallback plan was used. Error: {error}"
        return plan


def answer_travel_question(question: str, preferences: TravelPreferences | None = None) -> str:

    print("API KEY FOUND:", os.getenv("OPENAI_API_KEY") is not None)

    api_key = os.getenv("OPENAI_API_KEY") 
    if not api_key:
        return (
            "Add your OpenAI API key in the .env file to enable conversational AI. "
            "For now, use the planner form to get recommendations from the built-in budget destination data."
        )

    context = preferences.model_dump_json(indent=2) if preferences else "No user preferences provided yet."
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {
                "role": "system",
                "content": "You answer travel questions with practical, budget-conscious advice.",
            },
            {"role": "user", "content": f"User preferences:\n{context}\n\nQuestion: {question}"},
        ],
        temperature=0.6,
    )
    return response.choices[0].message.content or "I could not generate an answer."