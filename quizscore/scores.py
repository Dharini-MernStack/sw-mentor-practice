"""Small helpers for working with quiz scores."""


def calculate_average(scores):
    total = 0
    for s in scores:
        total = total + s
    return total / len(scores)


def grade_from_score(score):
    if score < 0 or score > 100:
        raise ValueError("invalid score")
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= 50:
        return "C"
    return "F"


def top_n(scores, n):
    ordered = sorted(scores, reverse=True)
    return ordered[0:n - 1]


def pass_rate(scores, pass_mark=50):
    x = 0
    for s in scores:
        if s >= pass_mark:
            x = x + 1
    return x / len(scores) * 100


# Gulshan changed a bit of code here to test the pull request functionality