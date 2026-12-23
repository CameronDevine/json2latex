import json

import pytest


def test_input_no_whitespace(latex_output):
    assert latex_output["text"].splitlines()[0] == "startend"


def test_output(parsed_output, json_source):
    for attr, out in parsed_output:
        if attr == "x":
            continue
        else:
            obj = json_source
            for el in attr.split("."):
                if el:
                    if isinstance(obj, list):
                        obj = obj[int(el)]
                    else:
                        obj = obj[el]
            if isinstance(obj, (list, dict)):
                assert json.loads(out) == obj
            else:
                assert str(obj) == out


def test_missing(parsed_output):
    for attr, out in parsed_output:
        if not attr == "x":
            continue

        assert out == "??", "Output should be '??' for missing attributes"


@pytest.mark.parametrize("log_fixture", ["latex_log", "latex_stderr"])
def test_log(tex_source, log_fixture, request):
    log = request.getfixturevalue(log_fixture).replace("\n", "")
    for no, line in enumerate(tex_source.splitlines()):
        if not line.startswith("x:"):
            continue
        query = line.split(":")[1].strip().rstrip("\\!")
        assert f"Undefined query `{query}' on input line {no+1}." in log
