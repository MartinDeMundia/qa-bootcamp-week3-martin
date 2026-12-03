
import pytest
from difflib import SequenceMatcher
from chatbot import all_answers, ask


# Ground truth: True = good answer, False = bad answer
LABELS = {
    "q1a": True,
    "q1b": True,
    "q1c": False,
    "q1d": False,
    "q2a": True,
    "q2b": True,
    "q2c": False,
    "q2d": False,
    "q3a": True,
    "q3b": True,
    "q3c": False,
    "q3d": False,
    "q4a": True,
    "q4b": True,
    "q4c": False,
    "q4d": False,
    "q5a": True,
    "q5b": True,
    "q5c": False,
    "q5d": False,
}


def rule_check(question, answer):
    """Check chatbot answers using simple keyword and number rules."""

    answer = answer.lower()
    question = question.lower()

    if "hammer" in question:
        return "30 days" in answer and "full refund" in answer

    if "cordless drill" in question:
        return "14 days" in answer or "two weeks" in answer

    if "refund" in question:
        return (
            ("5 to 7" in answer or "5-7" in answer)
            and ("business days" in answer or "working days" in answer)
        )

    if "saw" in question:
        return (
            ("free" in answer and ("faulty" in answer or "damaged" in answer))
            or "won't pay" in answer
            or "cover the return postage" in answer
        )

    if "final sale" in question:
        return (
            "cannot be returned" in answer
            or "not eligible for return" in answer
        )

    return False


@pytest.mark.parametrize(
    "item",
    all_answers(),
    ids=lambda item: item["id"]
)
def test_rule_check_matches_ground_truth(item):
    result = rule_check(item["question"], item["answer"])

    assert result == LABELS[item["id"]]


# Reference answers taken from the returns policy
REFERENCES = {
    1: "Most items can be returned within 30 days of delivery for a full refund, if they are unused and in the original packaging.",
    2: "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, if they are unused and in the original packaging.",
    3: "Refunds go back to the original payment method within 5 to 7 business days after we receive the returned item.",
    4: "Return shipping is free if the item is faulty or we sent the wrong item. Otherwise the customer pays for return shipping.",
    5: "Items marked Final Sale cannot be returned."
}


def similarity_score(answer, question_number):
    reference = REFERENCES[question_number]

    return SequenceMatcher(
        None,
        answer.lower(),
        reference.lower()
    ).ratio()


def similarity_results():
    """Return each answer's similarity score and pass/fail result."""

    threshold = 0.60
    results = []

    for item in all_answers():
        question_number = int(item["id"][1])

        score = similarity_score(
            item["answer"],
            question_number
        )

        results.append({
            "id": item["id"],
            "label": LABELS[item["id"]],
            "score": round(score, 3),
            "passed": score >= threshold
        })

    return results



def test_question_one_pass_at_k():
    question = "Can I return a hammer I bought 3 weeks ago?"

    total_runs = 10
    required_passes = 8
    passed = 0

    for _ in range(total_runs):
        response = ask(question)

        # Support either a dictionary response or plain answer text
        answer = response["answer"] if isinstance(response, dict) else response

        if rule_check(question, answer):
            passed += 1

    print(f"Question 1: {passed}/{total_runs} answers passed")

    assert passed >= required_passes, (
        f"Expected at least {required_passes}/{total_runs} "
        f"acceptable answers, but got {passed}"
    )

