def investment_decision(score):
    if score >= 0.75:
        return "🚀 STRONG INVEST (Go)"
    elif score >= 0.5:
        return "⚖️ Moderate (Consider)"
    else:
        return "❌ Weak Idea (No-Go)"