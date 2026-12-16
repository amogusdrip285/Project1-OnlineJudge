from judge.compare import outputs_match
from judge.verdict import TestOutcome, aggregate_submission, decide_test_verdict


def outcomes(*verdicts):
    return [TestOutcome(i + 1, v, 10 * (i + 1), 100 * (i + 1)) for i, v in enumerate(verdicts)]


def test_all_ac():
    v = aggregate_submission(max_points=100, outcomes=outcomes("AC", "AC"))
    assert (v.status, v.score, v.time_ms, v.memory_kb) == ("AC", 100, 20, 200)


def test_partial_floor():
    v = aggregate_submission(max_points=100, outcomes=outcomes("AC", "AC", "WA"))
    assert (v.status, v.score) == ("PARTIAL", 66)


def test_first_failed_verdict_when_none_pass():
    v = aggregate_submission(max_points=100, outcomes=outcomes("TLE", "WA"))
    assert (v.status, v.score) == ("TLE", 0)


def test_ce_truncates_output():
    v = aggregate_submission(
        max_points=100, outcomes=[], compile_failed=True, compile_output="x" * 20000
    )
    assert v.status == "CE" and len(v.compile_output) == 10240


def test_no_tests_is_se():
    assert aggregate_submission(max_points=100, outcomes=[]).status == "SE"


def test_compare_rules():
    assert outputs_match("8 \r\n-2\t\n\n\n", "8\n-2")
    assert not outputs_match("8 -2", "8\n-2")


def test_decide_priority():
    kw = dict(actual_output="1", expected_output="1")
    assert (
        decide_test_verdict(
            timed_out=True, memory_exceeded=True, exit_code=1, signal_num=None, **kw
        )
        == "TLE"
    )
    assert (
        decide_test_verdict(
            timed_out=False, memory_exceeded=False, exit_code=1, signal_num=None, **kw
        )
        == "RE"
    )
    assert (
        decide_test_verdict(
            timed_out=False, memory_exceeded=False, exit_code=0, signal_num=None, **kw
        )
        == "AC"
    )
