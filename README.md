# baseline_checker

Checks a tree of config files against a YAML rule set. Outputs JSON, HTML, or Markdown. No database.

Install: `pip install -e .`  
Run: `baseline-check check /path/to/configs --rules rules/ --out report.json`

Add your own rules under `rules/` and point at a dir that mirrors something like `/etc` (or a dump).
