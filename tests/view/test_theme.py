from nonet.view.theme import root_block

THEME = {
    "a": "1",
    "b": "red",
}

def test_root_block_wraps_tokens_in_root():
    result = root_block(THEME).strip()
    assert result.startswith(":root {")
    assert result.endswith("}")

def test_root_block_includes_each_token():
    result = root_block(THEME).strip()
    for name, value in THEME.items():
        assert f"--{name}: {value};" in result

def test_root_block_with_empty_theme_is_still_valid():
    result = root_block({}).strip()
    assert result.startswith(":root {")
    assert result.endswith("}")
