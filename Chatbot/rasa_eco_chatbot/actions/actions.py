from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import random

TIPS = [
    "Switch to LED bulbs — they use up to 75% less energy than incandescent bulbs.",
    "Fix leaks promptly — a single dripping tap can waste hundreds of liters a month.",
    "Bring reusable bags and bottles to cut single-use plastic waste.",
    "Run full loads in your dishwasher and washing machine to save water and energy.",
    "Choose products with minimal packaging and support brands that use recycled materials.",
    "Air-dry clothes when possible to reduce dryer energy use.",
    "Compost food scraps to reduce landfill waste and create nutrient-rich soil.",
    "Unplug chargers and idle electronics — many draw power even when off.",
    "Collect rainwater for garden watering to reduce mains water use.",
    "Plan meals and shop with a list to reduce food waste."
]

class ActionDailyTip(Action):
    def name(self) -> Text:
        return "action_daily_tip"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        tip = random.choice(TIPS)
        dispatcher.utter_message(text=f"Eco Tip: {tip}")
        return []
