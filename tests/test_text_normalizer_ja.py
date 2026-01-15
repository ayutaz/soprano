from soprano.utils.text_normalizer import clean_text


def test_clean_text_preserves_japanese_scripts():
    text = "ひらがな カタカナ 漢字"
    assert clean_text(text) == "ひらがな カタカナ 漢字。"


def test_clean_text_mixed_japanese_english():
    text = "Hello 日本語 World"
    assert clean_text(text) == "hello 日本語 world。"


def test_clean_text_japanese_punctuation_kept():
    text = "カタカナ。ひらがな！漢字？"
    assert clean_text(text) == "カタカナ。ひらがな！漢字？"


def test_clean_text_katakana_prolonged_sound_mark():
    text = "スーパーでコーヒー。"
    assert clean_text(text) == "スーパーでコーヒー。"
