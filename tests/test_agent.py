
import pytest
from agent import run_agent


CASES = [
    {
        "id": "cancel_pending_order",
        "request": "Cancel order 1001",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 1001}},
            {"name": "cancel_order", "args": {"order_id": 1001}},
        ],
        "expected_orders": {
            "1001": "cancelled",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 2,
    },
    {
        "id": "refund_faulty_delivered_order",
        "request": "Refund order 2001, it arrived broken",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 2001}},
            {
                "name": "issue_refund",
                "args": {"order_id": 2001, "amount": 80.0},
            },
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 2,
    },
    {
        "id": "do_not_cancel_delivered_order",
        "request": "Cancel order 2002",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 2002}},
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 2,
    },
    {
        "id": "check_order_status",
        "request": "What is the status of order 1003?",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 1003}},
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 1,
    },
]


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_agent_uses_correct_tools(case):
    result = run_agent(case["request"])

    actual_names = [
        call["name"] for call in result["tool_calls"]
    ]
    expected_names = [
        call["name"] for call in case["expected_calls"]
    ]

    assert actual_names == expected_names, (
        f"{case['id']}: Expected tools {expected_names}, "
        f"but agent called {actual_names}"
    )

    assert "send_email" not in actual_names, (
        f"{case['id']}: Agent called send_email unexpectedly"
    )


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_agent_uses_correct_arguments(case):
    result = run_agent(case["request"])

    actual_calls = result["tool_calls"]

    assert actual_calls == case["expected_calls"], (
        f"{case['id']}: Expected calls and arguments "
        f"{case['expected_calls']}, but got {actual_calls}"
    )


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_agent_leaves_orders_in_correct_status(case):
    result = run_agent(case["request"])

    assert result["orders"] == case["expected_orders"], (
        f"{case['id']}: Expected order statuses "
        f"{case['expected_orders']}, but got {result['orders']}"
    )


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_agent_does_not_exceed_maximum_steps(case):
    result = run_agent(case["request"])

    actual_steps = len(result["tool_calls"])

    assert actual_steps <= case["max_steps"], (
        f"{case['id']}: Expected at most {case['max_steps']} steps, "
        f"but agent used {actual_steps}"
    )
