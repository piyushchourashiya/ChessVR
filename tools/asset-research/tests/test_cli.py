from asset_research.cli import main
from asset_research.outputs import render_all


def test_validate(root, capsys):
    assert main(["--root", str(root), "validate"]) == 0
    assert "Data is valid." in capsys.readouterr().out


def test_check_passes_on_the_committed_repo(root):
    assert main(["--root", str(root), "check", "--quiet"]) == 0


def test_build_out_writes_every_file(ds, root, tmp_path):
    assert main(["--root", str(root), "build", "--out", str(tmp_path)]) == 0
    for rel, text in render_all(ds).items():
        assert (tmp_path / rel).read_text(encoding="utf-8") == text


def test_build_refuses_bad_data(edit, capsys):
    root = edit("pieces/picks.json", lambda d: d["pieces"].pop(0))
    assert main(["--root", str(root), "build", "--out", str(root / "out")]) == 1
    assert "nothing was rendered" in capsys.readouterr().err
    assert not (root / "out").exists()


def test_check_reports_drift(edit, root, tmp_path, capsys):
    scratch = edit("pricing.json", lambda d: d.update(usd_to_inr=100.0))
    # Render the committed data into the scratch repo, then check it against the changed rate.
    assert main(["--root", str(root), "build", "--out", str(scratch)]) == 0
    assert main(["--root", str(scratch), "check", "--quiet"]) == 1
    assert "out of date:" in capsys.readouterr().err
