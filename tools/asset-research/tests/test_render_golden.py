"""The committed docs and board must be exactly what the data renders to.

If this fails, run `python -m asset_research build` and commit the result.
"""

from asset_research.outputs import check_all, render_all


def test_generated_files_match_the_data(ds, root):
    drift = check_all(render_all(ds), root, context=1)
    report = "\n".join(f"--- {d.path}\n{d.diff[:2000] or '(missing)'}" for d in drift)
    assert not drift, f"Generated files are out of date. Run `python -m asset_research build`.\n{report}"


def test_rendering_is_deterministic(ds):
    assert render_all(ds) == render_all(ds)


def test_board_payload_cannot_close_the_script_tag(ds):
    html = next(text for path, text in render_all(ds).items() if path.suffix == ".html")
    assert "__BOARD_DATA__" not in html, "the placeholder must be replaced"
    assert html.count("</script>") == html.count("<script")
