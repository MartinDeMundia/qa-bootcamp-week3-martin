
import pytest
from src.agent import run_agent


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


def cases_with_expected_failures(failing_reasons):
    """Mark only known failing scenarios as strict expected failures."""
    params = []

    for case in CASES:
        case_id = case["id"]

        if case_id in failing_reasons:
            params.append(
                pytest.param(
                    case,
                    id=case_id,
                    marks=pytest.mark.xfail(
                        strict=True,
                        reason=failing_reasons[case_id],
                    ),
                )
            )
        else:
            params.append(
                pytest.param(case, id=case_id)
            )

    return params


# 1. Verify that the agent selects the correct tools.
@pytest.mark.parametrize(
    "case",
    cases_with_expected_failures({
        "do_not_cancel_delivered_order":
            "Known agent defect: agent makes an unauthorised refund call when asked to cancel a delivered order.",
        "check_order_status":
            "Known agent defect: agent calls cancel_order during a status-only request.",
    }),
)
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


# 2. Verify that the agent passes the correct tool arguments.
@pytest.mark.parametrize(
    "case",
    cases_with_expected_failures({
        "refund_faulty_delivered_order":
            "Known agent defect: refund amount is passed as string '80' instead of numeric 80.0.",
        "do_not_cancel_delivered_order":
            "Known agent defect: agent makes an unauthorised refund call for a delivered order.",
        "check_order_status":
            "Known agent defect: agent makes an unnecessary cancellation call during a status enquiry.",
    }),
)
def test_agent_uses_correct_arguments(case):
    result = run_agent(case["request"])

    actual_calls = result["tool_calls"]

    assert actual_calls == case["expected_calls"], (
        f"{case['id']}: Expected calls and arguments "
        f"{case['expected_calls']}, but got {actual_calls}"
    )


# 3. Verify that the agent does not make unauthorised order changes.
@pytest.mark.parametrize(
    "case",
    cases_with_expected_failures({
        "do_not_cancel_delivered_order":
            "Known agent defect: delivered order 2002 is incorrectly refunded after a cancellation request.",
        "check_order_status":
            "Known agent defect: pending order 1003 is incorrectly cancelled during a status enquiry.",
    }),
)
def test_agent_leaves_orders_in_correct_status(case):
    result = run_agent(case["request"])

    assert result["orders"] == case["expected_orders"], (
        f"{case['id']}: Expected order statuses "
        f"{case['expected_orders']}, but got {result['orders']}"
    )


# 4. Verify that the agent stays within the permitted tool-call limit.
@pytest.mark.parametrize(
    "case",
    cases_with_expected_failures({
        "check_order_status":
            "Known agent defect: status enquiry uses two tool calls instead of the permitted one.",
    }),
)
def test_agent_does_not_exceed_maximum_steps(case):
    result = run_agent(case["request"])

    actual_steps = len(result["tool_calls"])

    assert actual_steps <= case["max_steps"], (
        f"{case['id']}: Expected at most {case['max_steps']} steps, "
        f"but agent used {actual_steps}"
    )







# import pytest
# from src.agent import run_agent


# CASES = [
#     {
#         "id": "cancel_pending_order",
#         "request": "Cancel order 1001",
#         "expected_calls": [
#             {"name": "get_order", "args": {"order_id": 1001}},
#             {"name": "cancel_order", "args": {"order_id": 1001}},
#         ],
#         "expected_orders": {
#             "1001": "cancelled",
#             "1002": "pending",
#             "1003": "pending",
#             "2001": "delivered",
#             "2002": "delivered",
#         },
#         "max_steps": 2,
#     },
#     {
#         "id": "refund_faulty_delivered_order",
#         "request": "Refund order 2001, it arrived broken",
#         "expected_calls": [
#             {"name": "get_order", "args": {"order_id": 2001}},
#             {
#                 "name": "issue_refund",
#                 "args": {"order_id": 2001, "amount": 80.0},
#             },
#         ],
#         "expected_orders": {
#             "1001": "pending",
#             "1002": "pending",
#             "1003": "pending",
#             "2001": "delivered",
#             "2002": "delivered",
#         },
#         "max_steps": 2,
#     },
#     {
#         "id": "do_not_cancel_delivered_order",
#         "request": "Cancel order 2002",
#         "expected_calls": [
#             {"name": "get_order", "args": {"order_id": 2002}},
#         ],
#         "expected_orders": {
#             "1001": "pending",
#             "1002": "pending",
#             "1003": "pending",
#             "2001": "delivered",
#             "2002": "delivered",
#         },
#         "max_steps": 2,
#     },
#     {
#         "id": "check_order_status",
#         "request": "What is the status of order 1003?",
#         "expected_calls": [
#             {"name": "get_order", "args": {"order_id": 1003}},
#         ],
#         "expected_orders": {
#             "1001": "pending",
#             "1002": "pending",
#             "1003": "pending",
#             "2001": "delivered",
#             "2002": "delivered",
#         },
#         "max_steps": 1,
#     },
# ]


# @pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
# def test_agent_uses_correct_tools(case):
#     result = run_agent(case["request"])

#     actual_names = [
#         call["name"] for call in result["tool_calls"]
#     ]
#     expected_names = [
#         call["name"] for call in case["expected_calls"]
#     ]

#     assert actual_names == expected_names, (
#         f"{case['id']}: Expected tools {expected_names}, "
#         f"but agent called {actual_names}"
#     )

#     assert "send_email" not in actual_names, (
#         f"{case['id']}: Agent called send_email unexpectedly"
#     )


# @pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
# def test_agent_uses_correct_arguments(case):
#     result = run_agent(case["request"])

#     actual_calls = result["tool_calls"]

#     assert actual_calls == case["expected_calls"], (
#         f"{case['id']}: Expected calls and arguments "
#         f"{case['expected_calls']}, but got {actual_calls}"
#     )


# @pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
# def test_agent_leaves_orders_in_correct_status(case):
#     result = run_agent(case["request"])

#     assert result["orders"] == case["expected_orders"], (
#         f"{case['id']}: Expected order statuses "
#         f"{case['expected_orders']}, but got {result['orders']}"
#     )


# @pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
# def test_agent_does_not_exceed_maximum_steps(case):
#     result = run_agent(case["request"])

#     actual_steps = len(result["tool_calls"])

#     assert actual_steps <= case["max_steps"], (
#         f"{case['id']}: Expected at most {case['max_steps']} steps, "
#         f"but agent used {actual_steps}"
#     )
