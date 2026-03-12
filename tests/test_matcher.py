from the_same_characters.matcher.bazi_matcher import find_same_bazi


def test_find_same_bazi():
    parsed = [
        {"comment_id": 1, "username": "A", "jump_url": "u1", "bazi": "甲子-乙丑-丙寅-丁卯"},
        {"comment_id": 2, "username": "B", "jump_url": "u2", "bazi": "乙丑-丙寅-丁卯-戊辰"},
    ]
    matches = find_same_bazi("甲子-乙丑-丙寅-丁卯", parsed)
    assert len(matches) == 1
    assert matches[0].comment_id == 1
