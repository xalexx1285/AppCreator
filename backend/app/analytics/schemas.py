from pydantic import BaseModel


class LandingPageMetrics(BaseModel):
    pageviews: int
    cta_clicks: int = 0
    signups: int
    conversion_rate: float
