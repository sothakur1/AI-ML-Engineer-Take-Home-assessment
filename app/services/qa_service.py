"""Service layer for question-answering logic.

The goal is to keep this module pure and unit-testable. It should not depend
on FastAPI or HTTP details, only on abstract clients and plain models.
"""

from app.clients.november7_client import November7Client
from app.schemas.ask import QuestionRequest, AnswerResponse
from app.utils.parsing import (
    detect_intent,
    extract_member_name,
    extract_quantity,
    filter_messages_for_member,
    extract_car_count,
    extract_favorite_restaurants,
    find_related_messages,
    find_trip_message,
)

class QAService:
    # This layer contnet business logic for retrieval and reasoning to answer questions

    def __init__(self, client: November7Client | None = None) -> None:
        self._client = client or November7Client()

    async def answer(self, question: QuestionRequest) -> AnswerResponse:
        #Return answer for the given question.
        q_text = question.question
        
        page = await self._client.get_messages(skip=0, limit=500)
        messages = page.items
        
        if not messages:
            return AnswerResponse(
                answer="Could not find any member messages to answer your question."
            )
        
        member_name = extract_member_name(q_text, messages)
        if member_name is None:
            return AnswerResponse(
                answer=(
                    "Couldn't identify the member you're asking about. "
                    "Please include the member's full name in your question."
                )
            )
        member_messages = filter_messages_for_member(messages, member_name)
        intent = detect_intent(q_text)
        
        if intent == "quantity":
            relevant = find_related_messages(q_text, messages)
            qty = extract_quantity(relevant)
            if qty:
                return AnswerResponse(
                answer=f"{member_name} mentioned needing {qty} of that."
                )
            return AnswerResponse(
            answer=f"I couldn't find a clear quantity mentioned by {member_name}."
        )
    
        if intent == "car_count":
            count = extract_car_count(member_messages)
            if count is not None:
                return AnswerResponse(
                    answer=f"{member_name} has {count} car(s)."
                )
            return AnswerResponse(
                answer=f"I couldn't find how many cars {member_name} has in the messages."
            )  
        
        if intent == "favorite_restaurants":
            restaurants = extract_favorite_restaurants(member_messages)
            if restaurants:
                return AnswerResponse(
                    answer=f"{member_name}'s favorite restaurants are: {restaurants}."
                )
            return AnswerResponse(
                answer=f"I couldn't find any favorite restaurants for {member_name}."
            ) 
        
        if intent == "trip_time":
            trip_msg = find_trip_message(member_messages)
            if trip_msg:
                return AnswerResponse(
                    answer=(
                        f"From {member_name}'s messages I found this about a trip: "
                        f"\"{trip_msg}\""
                    )
                )
            return AnswerResponse(
                answer=f"I couldn't find any trip details for {member_name}."
            )
        
        #incase, if we don't have any answer for the give question 
        return AnswerResponse(
            answer=(
                "I can currently answer questions about trip plans, car counts, "
                "and favorite restaurants for a specific member. "
                "Please rephrase your question in one of those forms."
            )
        )
        

    
    
    
