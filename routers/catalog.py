from fastapi import APIRouter
from services.catalog_service import get_catalog_report

router = APIRouter(prefix="/catalog", tags=["Catalog"])

@router.get("/report")
def catalog_report():
    """
    Retorna um relatório simples com status dos itens.
    (Mock por enquanto)
    """
    return get_catalog_report()
