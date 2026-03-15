from pydantic import BaseModel

class SEORequest(BaseModel):
    content: str
    keyword: str

class SEOResponse(BaseModel):
    score: int
    suggestions: str
    ai_optimized_content: str
