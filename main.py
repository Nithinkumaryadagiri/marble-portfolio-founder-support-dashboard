"""Portfolio founder support and KPI dashboard."""
from dataclasses import dataclass

@dataclass
class Company:
    name: str
    revenue_growth_pct: float
    runway_months: float
    milestones_done: int
    milestones_total: int
    open_risks: int
    support_requests: int

def health_score(c):
    growth = min(max(c.revenue_growth_pct, 0) / 20.0, 1.0) * 30
    runway = min(c.runway_months / 18.0, 1.0) * 30
    milestones = (c.milestones_done / c.milestones_total * 25) if c.milestones_total else 0
    risk_penalty = min(c.open_risks * 3, 15)
    return round(growth + runway + milestones - risk_penalty, 2)

def support_priority(c):
    if c.runway_months < 6 or health_score(c) < 40: return "urgent founder support"
    if c.support_requests >= 3 or c.open_risks >= 3: return "active support this week"
    return "routine check in"

def portfolio_summary(companies):
    return {
        "companies": len(companies),
        "urgent": sum(1 for c in companies if support_priority(c).startswith("urgent")),
        "average_health": round(sum(health_score(c) for c in companies) / len(companies), 2) if companies else 0,
    }

def demo():
    companies = [
        Company("GridFlex", 18.0, 14.0, 8, 10, 1, 1),
        Company("HeatLoop", 6.0, 5.0, 4, 10, 4, 3),
        Company("CarbonLedger", 12.0, 11.0, 7, 9, 2, 4),
    ]
    print("Portfolio founder support dashboard")
    for c in sorted(companies, key=lambda x: health_score(x)):
        print(f"{c.name}: health {health_score(c)}/100, runway {c.runway_months} months, {support_priority(c)}")
    print("Portfolio summary:", portfolio_summary(companies))

if __name__ == "__main__":
    demo()
