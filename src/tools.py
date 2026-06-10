from urllib.parse import quote_plus
from models import BudgetBreakdown, DestinationRecommendation, TravelPreferences


DESTINATIONS = [
    {
        "city": "Lisbon",
        "country": "Portugal",
        "region": "Europe",
        "daily_cost": 75,
        "interests": ["food", "history", "beaches", "city life"],
        "description": "Sunny neighborhoods, affordable bakeries, viewpoints, day trips, and easy public transit.",
    },
    {
        "city": "Budapest",
        "country": "Hungary",
        "region": "Europe",
        "daily_cost": 60,
        "interests": ["history", "food", "city life"],
        "description": "Thermal baths, grand architecture, river walks, markets, and strong value for accommodation.",
    },
    {
        "city": "Chiang Mai",
        "country": "Thailand",
        "region": "Asia",
        "daily_cost": 35,
        "interests": ["nature", "food", "adventure", "culture"],
        "description": "Temples, night markets, cooking classes, mountain trips, and very affordable guesthouses.",
    },
    {
        "city": "Hanoi",
        "country": "Vietnam",
        "region": "Asia",
        "daily_cost": 32,
        "interests": ["food", "history", "culture", "city life"],
        "description": "Street food, old quarter walks, museums, coffee culture, and budget-friendly day tours.",
    },
    {
        "city": "Medellin",
        "country": "Colombia",
        "region": "South America",
        "daily_cost": 45,
        "interests": ["nature", "food", "city life", "adventure"],
        "description": "Green hills, modern transit, neighborhood tours, cafes, and nearby nature escapes.",
    },
    {
        "city": "Cusco",
        "country": "Peru",
        "region": "South America",
        "daily_cost": 50,
        "interests": ["history", "nature", "adventure", "culture"],
        "description": "Inca history, mountain scenery, markets, and access to Sacred Valley adventures.",
    },
    {
        "city": "Marrakesh",
        "country": "Morocco",
        "region": "Africa",
        "daily_cost": 45,
        "interests": ["history", "food", "culture", "shopping"],
        "description": "Markets, gardens, riads, Moroccan cuisine, and desert tour options.",
    },
    {
        "city": "Zanzibar",
        "country": "Tanzania",
        "region": "Africa",
        "daily_cost": 65,
        "interests": ["beaches", "history", "food", "nature"],
        "description": "Beach villages, Stone Town history, spice tours, and affordable guesthouses outside resort zones.",
    },
    {
        "city": "Mexico City",
        "country": "Mexico",
        "region": "North America",
        "daily_cost": 55,
        "interests": ["food", "history", "culture", "city life"],
        "description": "Museums, parks, markets, neighborhoods, and excellent food at every budget level.",
    },
    {
        "city": "Guatemala City and Antigua",
        "country": "Guatemala",
        "region": "Central America",
        "daily_cost": 42,
        "interests": ["history", "nature", "adventure", "food"],
        "description": "Colonial streets, volcano hikes, coffee farms, markets, and budget shuttles.",
    },
]


TRAVEL_WEBSITES = {
    "Flights": ["https://www.google.com/travel/flights", "https://www.skyscanner.com", "https://www.kayak.com"],
    "Hotels": ["https://www.booking.com", "https://www.hostelworld.com", "https://www.agoda.com"],
    "Transportation": ["https://www.rome2rio.com", "https://www.omio.com", "https://www.busbud.com"],
    "Travel Guides": ["https://www.lonelyplanet.com", "https://www.wikivoyage.org", "https://www.tripadvisor.com"],
    "Travel Insurance": ["https://www.worldnomads.com", "https://www.insuremytrip.com", "https://www.allianztravelinsurance.com"],
}


def recommend_destinations(preferences: TravelPreferences, limit: int = 3) -> list[DestinationRecommendation]:
    """Rank destinations using budget, region, and interest matches."""

    from urllib.parse import quote_plus

from models import BudgetBreakdown, DestinationRecommendation, TravelPreferences


DESTINATIONS = [
    {
        "city": "Lisbon",
        "country": "Portugal",
        "region": "Europe",
        "daily_cost": 75,
        "interests": ["food", "history", "beaches", "city life"],
        "description": "Sunny neighborhoods, affordable bakeries, viewpoints, day trips, and easy public transit.",
    },
    {
        "city": "Budapest",
        "country": "Hungary",
        "region": "Europe",
        "daily_cost": 60,
        "interests": ["history", "food", "city life"],
        "description": "Thermal baths, grand architecture, river walks, markets, and strong value for accommodation.",
    },
    {
        "city": "Chiang Mai",
        "country": "Thailand",
        "region": "Asia",
        "daily_cost": 35,
        "interests": ["nature", "food", "adventure", "culture"],
        "description": "Temples, night markets, cooking classes, mountain trips, and very affordable guesthouses.",
    },
    {
        "city": "Hanoi",
        "country": "Vietnam",
        "region": "Asia",
        "daily_cost": 32,
        "interests": ["food", "history", "culture", "city life"],
        "description": "Street food, old quarter walks, museums, coffee culture, and budget-friendly day tours.",
    },
    {
        "city": "Medellin",
        "country": "Colombia",
        "region": "South America",
        "daily_cost": 45,
        "interests": ["nature", "food", "city life", "adventure"],
        "description": "Green hills, modern transit, neighborhood tours, cafes, and nearby nature escapes.",
    },
    {
        "city": "Cusco",
        "country": "Peru",
        "region": "South America",
        "daily_cost": 50,
        "interests": ["history", "nature", "adventure", "culture"],
        "description": "Inca history, mountain scenery, markets, and access to Sacred Valley adventures.",
    },
    {
        "city": "Marrakesh",
        "country": "Morocco",
        "region": "Africa",
        "daily_cost": 45,
        "interests": ["history", "food", "culture", "shopping"],
        "description": "Markets, gardens, riads, Moroccan cuisine, and desert tour options.",
    },
    {
        "city": "Zanzibar",
        "country": "Tanzania",
        "region": "Africa",
        "daily_cost": 65,
        "interests": ["beaches", "history", "food", "nature"],
        "description": "Beach villages, Stone Town history, spice tours, and affordable guesthouses outside resort zones.",
    },
    {
        "city": "Mexico City",
        "country": "Mexico",
        "region": "North America",
        "daily_cost": 55,
        "interests": ["food", "history", "culture", "city life"],
        "description": "Museums, parks, markets, neighborhoods, and excellent food at every budget level.",
    },
    {
        "city": "Guatemala City and Antigua",
        "country": "Guatemala",
        "region": "Central America",
        "daily_cost": 42,
        "interests": ["history", "nature", "adventure", "food"],
        "description": "Colonial streets, volcano hikes, coffee farms, markets, and budget shuttles.",
    },
]


TRAVEL_WEBSITES = {
    "Flights": ["https://www.google.com/travel/flights", "https://www.skyscanner.com", "https://www.kayak.com"],
    "Hotels": ["https://www.booking.com", "https://www.hostelworld.com", "https://www.agoda.com"],
    "Transportation": ["https://www.rome2rio.com", "https://www.omio.com", "https://www.busbud.com"],
    "Travel Guides": ["https://www.lonelyplanet.com", "https://www.wikivoyage.org", "https://www.tripadvisor.com"],
    "Travel Insurance": ["https://www.worldnomads.com", "https://www.insuremytrip.com", "https://www.allianztravelinsurance.com"],
}


def recommend_destinations(preferences: TravelPreferences, limit: int = 3) -> list[DestinationRecommendation]:
    """Rank destinations using budget, region, and interest matches."""

    daily_budget = preferences.budget_usd / max(preferences.trip_days, 1) / max(preferences.travelers, 1)
    scored_destinations = []

    for destination in DESTINATIONS:
        region_score = 2 if preferences.region == "Anywhere" or destination["region"] == preferences.region else 0
        interest_score = len(set(preferences.interests) & set(destination["interests"]))
        budget_score = 3 if destination["daily_cost"] <= daily_budget else 0
        score = region_score + interest_score + budget_score
        scored_destinations.append((score, destination))

    scored_destinations.sort(key=lambda item: (item[0], -item[1]["daily_cost"]), reverse=True)

    recommendations = []
    for _, destination in scored_destinations[:limit]:
        recommendations.append(
            DestinationRecommendation(
                city=destination["city"],
                country=destination["country"],
                estimated_daily_cost=destination["daily_cost"],
                why_it_fits=destination["description"],
                best_for=destination["interests"][:4],
            )
        )

    return recommendations


def estimate_budget(preferences: TravelPreferences) -> BudgetBreakdown:
    """Create a simple beginner-friendly budget split."""

    total = preferences.budget_usd
    return BudgetBreakdown(
        accommodation=round(total * 0.35),
        food=round(total * 0.22),
        transportation=round(total * 0.23),
        activities=round(total * 0.12),
        buffer=round(total * 0.08),
    )


def create_search_links(destination: str) -> list[str]:
    query = quote_plus(destination)
    return [
        f"https://www.google.com/travel/flights?q=cheap+flights+to+{query}",
        f"https://www.booking.com/searchresults.html?ss={query}",
        f"https://www.tripadvisor.com/Search?q={query}+attractions",
        f"https://www.rome2rio.com/map/{query}",
    ]


def format_website_list() -> list[str]:
    websites = []
    for category, urls in TRAVEL_WEBSITES.items():
        websites.append(f"{category}: " + ", ".join(urls))
    return websites