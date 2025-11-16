

#Focus your unit tests on this service layer to keep feedback fast.


from fastapi.testclient import TestClient
from app.main import app
from app.api.v1.endpoints.ask import get_qa_service

class FakeQAService:
    async def answer(self, q):
        return AnswerResponse(answer="fake")

app.dependency_overrides[get_qa_service] = lambda: FakeQAService()
client = TestClient(app)
