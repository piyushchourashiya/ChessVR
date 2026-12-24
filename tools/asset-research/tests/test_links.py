from asset_research.links import Result, collect


def test_collect_groups_urls_by_pass(ds):
    urls = collect(ds, ["see [Meta](https://developers.meta.com/horizon/documentation/unity/unity-perf/)."])
    assert "https://www.fab.com/listings/3fb90c8c-5383-476a-8a7c-fddd2b3f7ed0" in urls["pieces"]
    assert "https://retratodetenochtitlan.mx/files/tenochtitlan_blender.html" in urls["world"]
    assert urls["docs"] == ["https://developers.meta.com/horizon/documentation/unity/unity-perf/"]
    assert not set(urls["world"]) & set(urls["pieces"])


def test_doc_urls_already_in_the_data_are_not_repeated(ds):
    url = ds.pieces.assets["mixamo"]["url"]
    assert collect(ds, [f"[x]({url})"])["docs"] == []


def test_result_ok():
    assert Result("pieces", "u", "200").ok
    assert Result("pieces", "u", "301").ok
    assert not Result("pieces", "u", "404").ok
    assert not Result("pieces", "u", "error: timed out").ok
