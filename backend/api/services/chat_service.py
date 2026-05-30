from ai.rag.chain import answer_question
from backend.api.schemas.response import ChatResponse, Source

class ChatService:
    @staticmethod
    def get_answer(question: str) -> ChatResponse:
        result = answer_question(question)
        
        sources = [Source(**source) for source in result["sources"]]
        
        return ChatResponse(
            answer=result["answer"],
            sources=sources
        )
