from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import uuid
from datetime import datetime

from app.dependencies import get_db
from app.schemas.pricing import PricingQuoteRequest, PricingQuoteResponse
from app.repositories.base_repo import BaseRepo
from app.models.room_type import RoomType
from app.models.pricing_rule import PricingRule
from services.core.pricing_engine import PricingEngine

router = APIRouter()

@router.post("/quote", response_model=PricingQuoteResponse)
def get_pricing_quote(
    quote_req: PricingQuoteRequest,
    db: Session = Depends(get_db)
):
    # Fetch RoomType
    room_type_repo = BaseRepo(RoomType, db)
    room_type = room_type_repo.get(quote_req.room_type_id)
    
    if not room_type:
        raise HTTPException(status_code=404, detail="RoomType not found")
        
    # Fetch Rules (Mocking repo call for now as we didn't implement PricingRuleRepo specific methods)
    # In real app: pricing_rule_repo.get_applicable_rules(...)
    rules = [] 
    
    total_price = PricingEngine.calculate_price(
        room_type,
        quote_req.check_in,
        quote_req.check_out,
        rules
    )
    
    return PricingQuoteResponse(total_price=total_price)
