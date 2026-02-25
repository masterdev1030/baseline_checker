from pathlib import Path

from jinja2 import Environment, PackageLoader, select_autoescape

from baseline_checker.core.result import RunResult


def write_html(out_path: Path, run_result: RunResult) -> None:
    env = Environment(
        loader=PackageLoader("baseline_checker", "templates"),
        autoescape=select_autoescape(["html"]),
    )
    tpl = env.get_template("report.html")
    html = tpl.render(
        total=run_result.total,
        passed=run_result.passed,
        failed=run_result.failed,
        results=[r.to_dict() for r in run_result.results],
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")
