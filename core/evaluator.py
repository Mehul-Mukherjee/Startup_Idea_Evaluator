def evaluate_startup(idea_data, weights):
    scores = {}

    for idea, factors in idea_data.items():
        total = 0
        for key, value in factors.items():
            weight = weights.get(key, 0)
            total += value * weight
        scores[idea] = round(total, 3)

    return dict(sorted(scores.items(), key=lambda x: x[1], reverse=True))