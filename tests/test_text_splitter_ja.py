from soprano.utils.text_splitter import split_and_recombine_text


def test_splitter_japanese_sentences():
    text = "これはテストです。次の文です！さらに？終わり"
    assert split_and_recombine_text(text) == [
        "これはテストです。",
        "次の文です！",
        "さらに？",
        "終わり",
    ]


def test_splitter_mixed_language():
    text = "Hello world. こんにちは。Next test?"
    assert split_and_recombine_text(text) == [
        "Hello world.",
        "こんにちは。",
        "Next test?",
    ]
