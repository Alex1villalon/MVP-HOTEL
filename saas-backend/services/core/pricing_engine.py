from datetime import datetime, timedelta
from typing import List
from app.models.room_type import RoomType
from app.models.pricing_rule import PricingRule, AdjustmentType

class PricingEngine:
    @staticmethod
    def calculate_price(
        room_type: RoomType, 
        check_in: datetime, 
        check_out: datetime, 
        rules: List[PricingRule]
    ) -> float:
        """
        Calculates total price applying pricing rules day by day.
        """
        total_price = 0.0
        current_date = check_in
        
        while current_date < check_out:
            daily_price = room_type.base_price
            
            # Apply rules for this specific day
            for rule in rules:
                if rule.start_date <= current_date <= rule.end_date:
                    if rule.adjustment_type == AdjustmentType.PERCENTAGE:
                        daily_price += daily_price * (rule.adjustment_value / 100)
                    elif rule.adjustment_type == AdjustmentType.FIXED:
                        daily_price += rule.adjustment_value
            
            total_price += daily_price
            current_date += timedelta(days=1)
            
        return round(total_price, 2)
