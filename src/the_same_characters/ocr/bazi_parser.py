import re

GAN = "甲乙丙丁戊己庚辛壬癸"
ZHI = "子丑寅卯辰巳午未申酉戌亥"
PILLAR_PATTERN = re.compile(rf"([{GAN}][{ZHI}])")


def normalize_bazi(text: str) -> str | None:
    """Extract and normalize bazi as 年-月-日-时 (4 pillars) from free text."""
    if not text:
        return None

    compact = re.sub(r"\s+", "", text)
    pillars = PILLAR_PATTERN.findall(compact)

    if len(pillars) < 4:
        return None
    normalized = "-".join(pillars[:4])
    return normalized
