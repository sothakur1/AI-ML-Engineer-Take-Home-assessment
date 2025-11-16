#Implementing helper function for text parsing, regex extraction
from __future__ import annotations

import re
from typing import Iterable, Optional, Literal

from app.schemas.november7 import Message
NUMBER_WORDS = {
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,
    "eleven": 11,
    "twelve": 12,
}
Intent = Literal["trip_time", "car_count", "favorite_restaurants","quantity","unknown"]

CAR_WORD = re.compile(r"\bcars?\b")
RESTAURANT_WORD = re.compile(r"\brestaurants?\b")
TRIP_WORD = re.compile(r"\btrip\b|\btravel\b|\bvacation\b|\bgoing to\b")

def detect_intent(question: str) -> Intent:
    q = question.lower()
    if "how many" in q or "how much" in q or "number of" in q:
        #Explicitly about cars
        if CAR_WORD.search(q):
            return "car_count"
        # Otherwise treat it as a generic quantity question
        return "quantity"

    #If its about Favorite restaurants
    if "favorite" in q and RESTAURANT_WORD.search(q):
        return "favorite_restaurants"

    #Trip or travel type
    if TRIP_WORD.search(q):
        return "trip_time"

    # non of the above then just Fallback
    return "unknown"

def find_related_messages(question, messages):
    q_tokens = set(question.lower().split())

    scored = []
    for msg in messages:
        overlap = len(q_tokens & set(msg.message.lower().split()))
        scored.append((overlap, msg))

    # Sort most related → least related
    scored.sort(reverse=True, key=lambda x: x[0])

    # Return top 2–3 relevant messages only
    return [m for _, m in scored[:3]]

def extract_quantity(messages: Iterable[Message]) -> Optional[str]:
    #Return a readable quantity (digit or number-word) from user's messages
    for msg in messages:
        text = msg.message

        # Look for numeric values
        m = re.search(r"\b(\d+)\b", text)
        if m:
            return m.group(1)

        # Look for number words like "ten", "four"
        lower = text.lower()
        for word in NUMBER_WORDS:
            if word in lower:
                return word

    return None

def extract_member_name(question: str, messages: Iterable[Message]) -> Optional[str]:    
    q = question.lower()

    # Build name list
    full_names = {m.user_name for m in messages}
    first_names = [name.split()[0].lower() for name in full_names]

    #Full name match
    for name in full_names:
        if name.lower() in q:
            return name

    #Unique first-name match
    for name in full_names:
        first = name.split()[0].lower()
        if first in q and first_names.count(first) == 1:
            return name

    return None


def filter_messages_for_member(messages: Iterable[Message], member_name: str) -> list[Message]:
    return [m for m in messages if m.user_name.lower() == member_name.lower()]

def extract_car_count(messages: Iterable[Message]) -> Optional[int]:    
    #look for pattern containing some string and integer and then it should contain cars    
    pattern = re.compile(r"(\d+)\s+cars?\b", re.IGNORECASE)
    for msg in messages:
        match = pattern.search(msg.message)
        if match:
            try:
                return int(match.group(1))
            except ValueError:
                continue
    return None

def extract_favorite_restaurants(messages: Iterable[Message]) -> Optional[str]:    
    #looking for pattern having favorite or favourite restaurants in it
    pattern = re.compile(
        r"(?:favorite|favourite)\s+restaurants?\s*(?:are|:)\s*(.+)",
        re.IGNORECASE,
    )
    for msg in messages:
        match = pattern.search(msg.message)
        if match:
            return match.group(1).strip()
    return None

def find_trip_message(messages: Iterable[Message]) -> Optional[str]:
    #looking the text of a message that has a trip message in it
    pattern = re.compile(r"\btrip\b", re.IGNORECASE)
    print(messages)
    for msg in messages:
        if pattern.search(msg.message):
            return msg.message
    return None

