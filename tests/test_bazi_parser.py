from the_same_characters.ocr.bazi_parser import normalize_bazi


def test_normalize_bazi_from_clean_text():
    assert normalize_bazi("甲子 乙丑 丙寅 丁卯") == "甲子-乙丑-丙寅-丁卯"


def test_normalize_bazi_from_noisy_text():
    text = "命盘: 年柱甲子, 月柱乙丑, 日柱丙寅, 时柱丁卯"
    assert normalize_bazi(text) == "甲子-乙丑-丙寅-丁卯"


def test_normalize_bazi_invalid():
    assert normalize_bazi("只有甲子乙丑") is None
