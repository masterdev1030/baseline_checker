from pathlib import Path
from typing import Any, Callable

from baseline_checker.core.result import CheckResult

from baseline_checker.checks import ssh_checks
from baseline_checker.checks import auth_checks
from baseline_checker.checks import kernel_checks
from baseline_checker.checks import file_checks
from baseline_checker.checks import value_checks
from baseline_checker.checks import sudoers_checks
from baseline_checker.checks import fstab_checks
from baseline_checker.checks import cron_checks
from baseline_checker.checks import grub_checks
from baseline_checker.checks import ini_checks
from baseline_checker.checks import limits_checks
from baseline_checker.checks import misc_checks

_REGISTRY: dict[str, Callable[..., Any]] = {}
for mod in (
    ssh_checks,
    auth_checks,
    kernel_checks,
    file_checks,
    value_checks,
    sudoers_checks,
    fstab_checks,
    cron_checks,
    grub_checks,
    ini_checks,
    limits_checks,
    misc_checks,
):
    for name in dir(mod):
        if name.startswith("check_"):
            _REGISTRY[name] = getattr(mod, name)


def get_check(name: str) -> Callable[..., Any] | None:
    if not name:
        return None
    return _REGISTRY.get(name.strip())
