
# Software Quality Assessment of Online Banking System
# Using McCall's and Boehm's Quality Models

def calculate_score(scores, weights):
    total = sum(scores[key] * weights[key] for key in scores)
    total_weight = sum(weights.values())
    return round(total / total_weight, 2)


def quality_level(score):
    if score >= 8.5:
        return "Excellent"
    elif score >= 7:
        return "Good"
    elif score >= 5:
        return "Average"
    else:
        return "Poor"


# McCall's Quality Model
mccall_scores = {
    "Correctness": 9,
    "Reliability": 8,
    "Efficiency": 8,
    "Integrity": 9,
    "Usability": 8,
    "Maintainability": 7,
    "Flexibility": 7
}

mccall_weights = {
    "Correctness": 0.20,
    "Reliability": 0.20,
    "Efficiency": 0.15,
    "Integrity": 0.20,
    "Usability": 0.10,
    "Maintainability": 0.10,
    "Flexibility": 0.05
}


# Boehm's Quality Model
boehm_scores = {
    "Reliability": 8,
    "Efficiency": 8,
    "Human Engineering": 8,
    "Testability": 7,
    "Understandability": 8,
    "Modifiability": 7,
    "Portability": 7
}

boehm_weights = {
    "Reliability": 0.20,
    "Efficiency": 0.15,
    "Human Engineering": 0.15,
    "Testability": 0.15,
    "Understandability": 0.15,
    "Modifiability": 0.10,
    "Portability": 0.10
}


# Display McCall results
print("\nONLINE BANKING SYSTEM")
print("SOFTWARE QUALITY ASSESSMENT")
print("=" * 45)

print("\nMcCall's Quality Model")
for factor, score in mccall_scores.items():
    print(f"{factor}: {score}/10")

mccall_result = calculate_score(
    mccall_scores, mccall_weights
)

print("McCall Score:", mccall_result)
print("Quality:", quality_level(mccall_result))


# Display Boehm results
print("\nBoehm's Quality Model")
for factor, score in boehm_scores.items():
    print(f"{factor}: {score}/10")

boehm_result = calculate_score(
    boehm_scores, boehm_weights
)

print("Boehm Score:", boehm_result)
print("Quality:", quality_level(boehm_result))


# Overall result
overall = round(
    (mccall_result + boehm_result) / 2, 2
)

print("\n" + "=" * 45)
print("FINAL SOFTWARE QUALITY RESULT")
print("Overall Score:", overall, "/10")
print("Overall Quality:", quality_level(overall))
print("=" * 45)
