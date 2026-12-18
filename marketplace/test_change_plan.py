"""Unit test of the ChangePlan rule for the software development offer.

Run:  python -m pytest test_change_plan.py   (from this folder, with requirements.txt installed)
Mutant killed: changing `m >= n` to `m > n` fails test_same_or_more_flows (flows-3 -> flows-3);
dropping the `offer_id != DEV_OFFER` check fails test_other_offer_never_changes.
"""
import os
from datetime import date

os.environ.setdefault("PUBLISHER_TENANT_ID", "test")
os.environ.setdefault("CLIENT_ID", "test")
os.environ.setdefault("SESSION_SECRET", "test")
os.environ.setdefault("DB_PATH", ":memory:")

from app import DEV_OFFER, _term_end, change_plan_decision  # noqa: E402

END = date(2027, 3, 31)


def d(offer, a, b, end=END, today=date(2027, 1, 15)):
    return change_plan_decision(offer, a, b, end, today)[0]


def test_decrease_inside_term_fails():
    assert d(DEV_OFFER, "flows-5", "flows-2") == "Failure"
    assert d(DEV_OFFER, "flows-10", "flows-1") == "Failure"


def test_increase_succeeds():
    assert d(DEV_OFFER, "flows-1", "flows-2") == "Success"
    assert d(DEV_OFFER, "flows-5", "flows-10") == "Success"


def test_same_or_more_flows():
    assert d(DEV_OFFER, "flows-3", "flows-3") == "Success"


def test_decrease_on_last_day_or_at_renewal_succeeds():
    assert d(DEV_OFFER, "flows-5", "flows-3", today=date(2027, 3, 31)) == "Success"
    assert d(DEV_OFFER, "flows-5", "flows-3", today=date(2027, 3, 30)) == "Success"  # endDate may be the day after
    assert d(DEV_OFFER, "flows-5", "flows-3", today=date(2027, 4, 1)) == "Success"
    assert d(DEV_OFFER, "flows-5", "flows-3", today=date(2027, 3, 29)) == "Failure"


def test_unknown_term_end_fails_a_decrease_only():
    assert d(DEV_OFFER, "flows-5", "flows-3", end=None) == "Failure"
    assert d(DEV_OFFER, "flows-3", "flows-5", end=None) == "Success"


def test_architect_plans_and_mixed_changes_succeed():
    assert d(DEV_OFFER, "architect-active", "architect-advisory") == "Success"
    assert d(DEV_OFFER, "flows-5", "architect-handson") == "Success"
    assert d(DEV_OFFER, "architect-handson", "flows-1") == "Success"


def test_other_offer_never_changes():
    assert d("temy-digital-workers", "flows-5", "flows-1") == "Success"
    assert d(None, "flows-5", "flows-1") == "Success"


def test_term_end_parsing():
    assert _term_end({"term": {"endDate": "2027-03-31T00:00:00Z"}}) == END
    assert _term_end({"term": {"endDate": "2027-03-31"}}) == END
    assert _term_end({"term": {}}) is None
    assert _term_end({}) is None
    assert _term_end({"term": {"endDate": "garbage"}}) is None
