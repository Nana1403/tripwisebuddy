from typing import List, Optional
from pydantic import BaseModel, Field


class TravelPreferences(BaseModel):
    """User inputs collected from the Streamlit form."""

    home_city: str = Field(default="", description="Where the traveler starts from")
    budget_usd: int = Field(gt=0, description="Total trip budget in US dollars")
    trip_days: int = Field(gt=0, le=30, description="Length of the trip in days")
    travel_style: str = Field(description="Preferred travel pace and comfort level")
    interests: List[str] = Field(default_factory=list, description="Travel interests")
    region: str = Field(description="Preferred destination region")
    travelers: int = Field(default=1, gt=0, le=10, description="Number of travelers")


class BudgetBreakdown(BaseModel):
    accommodation: int
    food: int
    transportation: int
    activities: int
    buffer: int


class DestinationRecommendation(BaseModel):
    city: str
    country: str
    estimated_daily_cost: int
    why_it_fits: str
    best_for: List[str]


class ItineraryDay(BaseModel):
    day: int
    title: str
    morning: str
    afternoon: str
    evening: str
    estimated_cost: int


class TravelPlan(BaseModel):
    summary: str
    destinations: List[DestinationRecommendation]
    itinerary: List[ItineraryDay]
    budget: BudgetBreakdown
    money_saving_tips: List[str]
    useful_websites: List[str]
    notes: Optional[str] = None