import os
import subprocess
import traceback

import pytest

from hermes_cli import gateway_windows


@pytest.mark.platforms("windows")
def test_decision_debug(tmp_path, monkeypatch):
    from hermes_cli import gateway_windows_startup as st

    monkeypatch.setenv("APPDATA", str(tmp_path / "AppData" / "Roaming"))
    home = tmp_path / "hermes"
    home.mkdir()
    monkeypatch.setenv("HERMES_HOME", str(home))
    script = gateway_windows.get_task_script_path()
    script.with_suffix(".vbs").write_text("WScript.Quit 0\r\n", encoding="utf-16")
    print("SCRIPT", script)
    try:
        with st._locked(script):
            print("LOCKED ok; gen", repr(st._generation(script)))
            print("UPDATE", st._update_running(st.update_marker_for(script.with_suffix(".vbs"))))
    except Exception:
        print("LOCKFAIL", traceback.format_exc())
    print("DECIDE", st.decide(script, "", "logon"))
    argv, env, cwd = st._decision_command()
    full = dict(os.environ)
    full.update(dict(env))
    code = ("import os, traceback\nfrom hermes_cli import gateway_windows as w, gateway_windows_startup as st\n"
            "s = w.get_task_script_path(); print('CHILD SCRIPT', s, os.environ.get('HERMES_HOME'))\n"
            "print('CHILD DECIDE', st.decide(s, '', 'logon'))\n")
    done = subprocess.run([argv[0], "-c", code], env=full, cwd=cwd, capture_output=True, text=True, timeout=120,
                          check=False)
    print("CHILD RC", done.returncode, done.stdout[-3000:], done.stderr[-3000:])
    pytest.fail("debug")
