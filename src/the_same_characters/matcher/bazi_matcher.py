from the_same_characters.models import MatchResult


def find_same_bazi(target_bazi: str, parsed_records: list[dict]) -> list[MatchResult]:
    matches: list[MatchResult] = []
    for record in parsed_records:
        bazi = record.get("bazi")
        if bazi and bazi == target_bazi:
            matches.append(
                MatchResult(
                    comment_id=record["comment_id"],
                    username=record["username"],
                    bazi=bazi,
                    jump_url=record["jump_url"],
                )
            )
    return matches
