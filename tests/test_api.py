from style50 import Style50


def test_results_do_not_depend_on_other_files(tmp_path):
    f1 = tmp_path / "a.py"
    f2 = tmp_path / "b.py"
    # Needs a tab and newlines deleted
    f1.write_text("def f():\n\treturn 1\n\n\n\n\nx = 1\n", encoding="utf-8")
    # Needs only a space deleted
    f2.write_text("x  = 1\n", encoding="utf-8")

    first, second = Style50("json").check([str(f1), str(f2)])["files"]
    assert [first] == Style50("json").check([str(f1)])["files"]
    assert [second] == Style50("json").check([str(f2)])["files"]
    assert first["warn_chars"] != []
    assert second["warn_chars"] == []
    assert second["loc"] == 1
