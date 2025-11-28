from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class AutocompleteRequest(BaseModel):
    code: str
    cursorPosition: int
    language: str = "python"

@router.post("/autocomplete")
def autocomplete(data: AutocompleteRequest):
    code = data.code

    if "def " in code:
        suggestion = ":\n    pass"
    elif "print" in code:
        suggestion = '("Hello World")'
    else:
        suggestion = "# continue typing..."

    return {"suggestion": suggestion}
