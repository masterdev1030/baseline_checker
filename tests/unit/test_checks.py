from pathlib import Path

import pytest

from baseline_checker.checks import get_check
from baseline_checker.checks.ssh_checks import check_ssh_option
from baseline_checker.checks.kernel_checks import check_sysctl_value
from baseline_checker.core.result import CheckResult


def test_get_check():
    assert get_check("check_ssh_option") is not None
    assert get_check("check_sysctl_value") is not None
    assert get_check("nonexistent") is None


def test_check_ssh_option_pass():
    rule = {"id": "t1", "option": "Protocol", "value": "2"}
    parsed = {"Protocol": "2", "Port": "22"}
    r = check_ssh_option(rule, Path("/fake"), parsed)
    assert r is not None
    assert r.passed
    assert "2" in (r.evidence or "")


def test_check_ssh_option_fail():
    rule = {"id": "t2", "option": "PermitRootLogin", "value": "no"}
    parsed = {"PermitRootLogin": "yes"}
    r = check_ssh_option(rule, Path("/fake"), parsed)
    assert r is not None
    assert not r.passed


def test_check_sysctl_value():
    rule = {"id": "t3", "key": "net.ipv4.ip_forward", "value": "0"}
    parsed = {"net.ipv4.ip_forward": "0"}
    r = check_sysctl_value(rule, Path("/fake"), parsed)
    assert r is not None
    assert r.passed
