from fastapi import FastAPI
from models import Profile
from database import Base, engine
import db_models

from pydantic import BaseModel, Field
from llm_service import generate_response
from fastapi import HTTPException
from search_service import get_search_resources, search_documents

from groq import (
    AuthenticationError,
    RateLimitError,
    APIConnectionError,
    APITimeoutError,
    APIStatusError,
)

from services import (
    create_profile,
    get_profiles,
    get_profile,
    update_profile,
    delete_profile,
)

app = FastAPI()

# Create database table if they already doesn't exist
Base.metadata.create_all(bind=engine)


# POST /profiles
@app.post("/profiles")
def create(profile: Profile):
    return create_profile(profile)


# GET /profiles
@app.get("/profiles")
def get_all():
    return get_profiles()


# GET a specific profile
@app.get("/profile/{profile_id}")
def get_one(profile_id: int):
    return get_profile(profile_id)


@app.put("/profile/{profile_id}")
def update(profile_id: int, profile: Profile):
    return update_profile(profile_id, profile)


@app.delete("/profile/{profile_id}")
def delete(profile_id: int):
    return delete_profile(profile_id)


class PromptRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=2000)


@app.post("/ai/generate")
def generate_ai(request: PromptRequest):

    if not request.prompt.strip:
        raise HTTPException(status_code=422, details="Prompt cannot be blank")

    try:
        result = generate_response(request.prompt)
        return {"response": result}

    except AuthenticationError:
        raise HTTPException(status_code=502, detail="AI Provider authentication failed")

    except RateLimitError:
        raise HTTPException(status_code=503, detail="AI provider quota expired")

    except APITimeoutError:
        raise HTTPException(status_code=504, detail="AI provider timeout")

    except APIStatusError:
        raise HTTPException(status_code=502, detail="AI provider request failed")


class SearchRequest(BaseModel):
    query: str = Field(min_length=1, max_length=2000)
    top_k: int = Field(default=3, ge=1, le=15)


@app.post("/search")
def search(request: SearchRequest):
    # Validate whitespace-only query
    query = request.query.strip()
    if not query:
        raise HTTPException(status_code=422, detail="Query must not be empty")
    # Retrieve cached resources
    documents, embeddings = get_search_resources()
    # Perform semantic search
    results = search_documents(
        query,
        documents,
        embeddings,
        top_k=request.top_k,
    )
    # Return response
    return {"query": query, "results": results}
