import json
from pathlib import Path
import subprocess
import sys

import pytest


@pytest.fixture(scope="session")
def tex_source():
    return Path(__file__).with_name("test.tex").read_text(encoding="utf-8")


@pytest.fixture(scope="session")
def json_source():
    with Path(__file__).with_name("test.json").open(encoding="utf-8") as file:
        return json.load(file)


@pytest.fixture(scope="session")
def latex_output(tmp_path_factory, tex_source, json_source):
    """Return extracted PDF text, the pdflatex log, and compiler stdout."""
    workdir = tmp_path_factory.mktemp("latex")
    (workdir / "test.tex").write_text(tex_source, encoding="utf-8")
    (workdir / "test.json").write_text(json.dumps(json_source), encoding="utf-8")
    subprocess.run(
        [
            sys.executable,
            "-m",
            "json2latex",
            str(workdir / "test.json"),
            "data",
            str(workdir / "out.tex"),
        ],
        check=True,
        timeout=60,
    )
    result = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "test.tex"],
        cwd=workdir,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        timeout=300,
    )
    if result.returncode:
        pytest.fail(f"pdflatex exited with {result.returncode}:\n{result.stdout}")
    text = subprocess.run(
        ["pdftotext", "test.pdf", "-"],
        cwd=workdir,
        capture_output=True,
        text=True,
        check=True,
        timeout=60,
    ).stdout
    return {
        "text": text,
        "log": (workdir / "test.log").read_text(errors="replace"),
        "stdout": result.stdout,
    }


@pytest.fixture
def output_lines(latex_output):
    return [line.strip() for line in latex_output["text"].splitlines() if line.strip()]


@pytest.fixture
def parsed_output(output_lines):
    assert output_lines
    output = []
    for line in output_lines[1:]:
        attr, _, remainder = line.replace("”", '"').partition(":")
        out = remainder.strip()
        assert out.endswith("!"), "Output should end with '!'"
        output.append((attr.strip(), out.strip("!")))
    return output


@pytest.fixture
def latex_log(latex_output):
    return latex_output["log"]


@pytest.fixture
def latex_stderr(latex_output):
    return latex_output["stdout"]
