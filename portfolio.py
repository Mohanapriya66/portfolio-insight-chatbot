
def analyze_portfolio(user_input):
    risk = user_input.risk_level
    sectors = ", ".join(user_input.sectors)
    amount = user_input.investment_amount

    return {
        "summary": f"Based on a {risk} risk profile and sectors {sectors}, your ₹{amount} investment is diversified moderately.",
        "recommendation": "Consider adding more exposure to emerging sectors for better growth."
    }
