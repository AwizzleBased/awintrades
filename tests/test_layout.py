def test_docs_and_tests_not_published(site):
    assert not (site / "docs").exists()
    assert not (site / "tests").exists()
