"""Keep external access warnings distinct from broken links in Lychee's report."""

import json
import os
import subprocess
import sys
from pathlib import Path


def retry_tls(url):
    # Lychee can fail the FSF handshake even when the runner's curl verifies it.
    # Only retry this known public address, never an arbitrary URL from a PR.
    if url != "https://www.fsf.org/licensing/":
        return False
    result = subprocess.run(
        ["curl", "--silent", "--show-error", "--proto", "=https", "--max-time", "20",
         "--output", os.devnull, "--write-out", "%{http_code}", url],
        text=True,
        capture_output=True,
    )
    return result.returncode == 0 and result.stdout == "200"


def main():
    report = json.loads(Path("lychee/report.json").read_text())
    if os.environ["LYCHEE_STATUS"] not in {"0", "2"} or not report["successful"]:
        sys.exit("Lychee failed to run or verified no external links.")

    broken = warnings = retried = 0
    for group in ("error_map", "timeout_map"):
        for source, links in report[group].items():
            for link in links:
                url, status = link["url"], link["status"]
                if "HandshakeFailure" in status["text"] and retry_tls(url):
                    retried += 1
                    print(f"Verified with curl: {url}")
                    continue
                if group == "timeout_map" or status.get("code") in {403, 429}:
                    level = "warning"
                    warnings += 1
                else:
                    level = "error"
                    broken += 1
                message = f"{source} — {url} — {status['text']}"
                message = message.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
                print(f"::{level}::{message}")

    # Never let a crash, empty result, or unrecognized failure appear successful.
    failures = report["errors"] + report["timeouts"]
    if (
        failures != broken + warnings + retried
        or report["unknown"]
        or (os.environ["LYCHEE_STATUS"] == "2" and not failures)
    ):
        sys.exit("Unexpected Lychee result. See the full report in the previous step.")
    summary = (
        f"External links — {report['successful'] + retried} verified, "
        f"{warnings} blocked or timed out, {broken} broken."
    )
    print(summary)
    if "GITHUB_STEP_SUMMARY" in os.environ:
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as output:
            print(summary, file=output)
    return int(broken > 0)


if __name__ == "__main__":
    sys.exit(main())
