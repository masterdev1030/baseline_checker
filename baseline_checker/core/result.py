from dataclasses import dataclass, field
from typing import Any, Optional


@dataclass
class CheckResult:
    rule_id: str
    passed: bool
    message: str
    evidence: Optional[str] = None
    path: Optional[str] = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "rule_id": self.rule_id,
            "passed": self.passed,
            "message": self.message,
            "evidence": self.evidence,
            "path": self.path,
        }


@dataclass
class RunResult:
    results: list[CheckResult] = field(default_factory=list)
    total: int = 0
    passed: int = 0
    failed: int = 0

    def add(self, r: CheckResult) -> None:
        self.results.append(r)
        self.total += 1
        if r.passed:
            self.passed += 1
        else:
            self.failed += 1
