import json
from pathlib import Path
import subprocess
import sys

import config as c


def run_frontend(tmp_path, scenario):
    with subprocess.Popen([sys.executable, str(Path(__file__).with_name("frontend_worker.py")), str(tmp_path), scenario],
                          cwd=c.ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          creationflags=subprocess.CREATE_NO_WINDOW) as process:
        try:
            _, stderr = process.communicate(timeout=60)
            result_file = tmp_path / "result.json"
            assert result_file.exists(), stderr.decode(errors="replace")
            result = json.loads(result_file.read_text())
            assert result["ok"], result.get("error")
        finally:
            if process.poll() is None:
                process.kill()
                process.wait(timeout=c.SHUTDOWN_SECONDS)


def test_automatic_lookup_rows_retry_and_blank_start_without_saved_cover(tmp_path):
    run_frontend(tmp_path, "lookup")


def test_reorder_keeps_focus_on_same_track_action(tmp_path):
    run_frontend(tmp_path, "reorder")


def test_remove_keeps_focus_on_next_or_previous_track_action(tmp_path):
    run_frontend(tmp_path, "remove")


def test_editing_checked_link_clears_tooltip_until_new_title_is_checked(tmp_path):
    run_frontend(tmp_path, "title-tooltip")
