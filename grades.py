"""Turn a percentage score (0-100) into a letter grade."""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError("score must be between 0 and 100")
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= 60:
        return "C"
    if score >= 40:
        return "D"
    return "F"


if __name__ == "__main__":
    for s in (95, 90, 80, 75, 50, 10):
        print(s, letter_grade(s))
