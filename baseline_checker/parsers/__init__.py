from pathlib import Path
from typing import Any, Callable

from baseline_checker.parsers import ssh
from baseline_checker.parsers import pam
from baseline_checker.parsers import sysctl
from baseline_checker.parsers import key_value
from baseline_checker.parsers import generic_ini
from baseline_checker.parsers import sudoers
from baseline_checker.parsers import limits
from baseline_checker.parsers import fstab
from baseline_checker.parsers import cron
from baseline_checker.parsers import grub

_REGISTRY: dict[str, Callable[[Path], Any]] = {
    "ssh": ssh.parse,
    "sshd": ssh.parse,
    "pam": pam.parse,
    "sysctl": sysctl.parse,
    "key_value": key_value.parse,
    "kv": key_value.parse,
    "ini": generic_ini.parse,
    "sudoers": sudoers.parse,
    "limits": limits.parse,
    "fstab": fstab.parse,
    "cron": cron.parse,
    "grub": grub.parse,
}


def get_parser(name: str) -> Callable[[Path], Any] | None:
    if not name:
        return None
    return _REGISTRY.get(name.strip().lower())
