from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()

MODEL = "gemini-3.5-flash-lite"


class Invoice(BaseModel):
    buyer: str
    quantity: int
    unit_price: float
    total: float


class PackingList(BaseModel):
    buyer: str
    quantity: int


def extract_data(text, schema):
    client = genai.Client()
    response = client.models.generate_content(
        model=MODEL,
        contents="Extract the data from this trade document:\n" + text,
        config={
            "response_mime_type": "application/json",
            "response_schema": schema,
        },
    )
    return response.parsed.model_dump()
