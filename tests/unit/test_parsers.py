from pathlib import Path

import pytest

from baseline_checker.parsers import get_parser
from baseline_checker.parsers import ssh, sysctl, pam, key_value, fstab, limits, grub


def test_get_parser():
    assert get_parser("ssh") is not None
    assert get_parser("unknown") is None
    assert get_parser("") is None


def test_ssh_parser(fixtures_dir):
    p = fixtures_dir / "etc" / "ssh" / "sshd_config"
    data = ssh.parse(p)
    assert data.get("Protocol") == "2"
    assert data.get("PermitRootLogin") == "no"


def test_sysctl_parser(fixtures_dir):
    p = fixtures_dir / "etc" / "sysctl.conf"
    data = sysctl.parse(p)
    assert data.get("net.ipv4.ip_forward") == "0"
    assert data.get("fs.protected_symlinks") == "1"


def test_pam_parser(fixtures_dir):
    p = fixtures_dir / "etc" / "pam.d" / "login"
    data = pam.parse(p)
    assert len(data) >= 1
    assert any("pam_tally2" in (e.get("module") or "") for e in data)


def test_fstab_parser(fixtures_dir):
    p = fixtures_dir / "etc" / "fstab"
    data = fstab.parse(p)
    assert len(data) >= 1
    assert "noauto" in (data[0].get("options") or [])


def test_limits_parser(fixtures_dir):
    p = fixtures_dir / "etc" / "security" / "limits.conf"
    data = limits.parse(p)
    assert len(data) >= 1
    assert any(e.get("item") == "nofile" for e in data)


def test_grub_parser(fixtures_dir):
    p = fixtures_dir / "etc" / "default" / "grub"
    data = grub.parse(p)
    assert data.get("GRUB_TIMEOUT") == "5"
