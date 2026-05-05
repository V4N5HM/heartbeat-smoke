import subprocess
import os


def test_hello_py_exists():
    assert os.path.exists("hello.py"), "hello.py must exist in the repository"


def test_hello_output_and_exit_code():
    result = subprocess.run(["python3", "hello.py"], capture_output=True, text=True)
    assert result.returncode == 0
    assert result.stdout.strip() == "Hello from heartbeat smoke test"
