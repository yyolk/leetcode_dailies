def fetch_challenge_question_id(
    slug: str,
    session: str,
    csrf: str,
    yyyymmdd: str | None = None,
) -> str | None:
    """Fetch the daily-specific challengeQuestionId for a problem slug.

    The ApplyTimeTravelTicketV2 mutation requires the challengeQuestion.id
    (e.g. 2869), not the regular problem questionId.

    First try question(titleSlug).challengeQuestion.id (works for the
    current daily). For past dailies that returns null, fall back to
    dailyCodingChallengeV2 for the date's year/month and match on date.
    """
    # Primary: per-slug challengeQuestion (current daily only).
    query = {
        "query": """
            query qdChallengeQuestion($titleSlug: String!) {
                question(titleSlug: $titleSlug) {
                    challengeQuestion {
                        id
                        date
                    }
                }
            }
        """,
        "variables": {"titleSlug": slug},
        "operationName": "qdChallengeQuestion",
    }
    response = leetcode_http.request(
        "post",
        f"{LEETCODE_BASE_URL}/graphql/",
        headers=_session_headers(csrf, f"{LEETCODE_BASE_URL}/problems/{slug}/"),
        cookies=_session_cookies(session, csrf),
        json=query,
        timeout=30,
    )
    raise_for_leetcode_status(response)
    data = response.json().get("data", {}).get("question", {})
    challenge = data.get("challengeQuestion") or {}
    challenge_id = challenge.get("id")
    if challenge_id:
        return str(challenge_id)

    # Fallback: monthly challenge list for past dailies.
    if not yyyymmdd or not DATE_TITLE_RE.match(yyyymmdd):
        return None
    try:
        day = datetime.strptime(yyyymmdd, "%Y%m%d")
    except ValueError:
        return None
    monthly = {
        "query": """
            query dailyCodingQuestionRecords($year: Int!, $month: Int!) {
                dailyCodingChallengeV2(year: $year, month: $month) {
                    challenges {
                        date
                        id
                        question {
                            titleSlug
                        }
                    }
                }
            }
        """,
        "variables": {"year": day.year, "month": day.month},
        "operationName": "dailyCodingQuestionRecords",
    }
    response = leetcode_http.request(
        "post",
        f"{LEETCODE_BASE_URL}/graphql/",
        headers=_session_headers(csrf, f"{LEETCODE_BASE_URL}/"),
        cookies=_session_cookies(session, csrf),
        json=monthly,
        timeout=30,
    )
    raise_for_leetcode_status(response)
    challenges = (
        response.json()
        .get("data", {})
        .get("dailyCodingChallengeV2", {})
        .get("challenges")
        or []
    )
    target = day.strftime("%Y-%m-%d")
    for item in challenges:
        if item.get("date") == target:
            cid = item.get("id")
            if cid:
                return str(cid)
    return None
