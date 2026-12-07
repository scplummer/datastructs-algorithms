"""Smoke test for the editable package installation."""


def test_package_imports():
    import dsa

    assert dsa.__name__ == "dsa"
