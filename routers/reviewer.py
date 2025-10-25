from fastapi import APIRouter
from services.reviewer_service import get_review_summary

router = APIRouter(prefix="/reviewer", tags=["Reviewer"])

@router.get("/summary")
def reviewer_summary():
    """
    Retorna um resumo simples das avaliações.
    (Mock por enquanto)
    """
    return get_review_summary()
