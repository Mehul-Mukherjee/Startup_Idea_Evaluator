def normalize(data):
    normalized = {}

    for idea, factors in data.items():
        normalized[idea] = {}
        for key, value in factors.items():
            normalized[idea][key] = value / 10  # assume input out of 10

    return normalized