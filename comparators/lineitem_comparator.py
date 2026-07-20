from utils.normalizer import normalize


def compare_line_items(
    before_rows,
    after_rows
):

    results = []

    matched = 0
    failed = 0

    before_map = {

        row.get("topic", ""): row
        for row in before_rows
    }

    after_map = {

        row.get("topic", ""): row
        for row in after_rows
    }

    topics = (
        set(before_map.keys()) |
        set(after_map.keys())
    )

    for topic in topics:

        before_row = before_map.get(topic, {})
        after_row = after_map.get(topic, {})

        before_value = normalize(
            before_row.get(
                "topic_value",
                ""
            )
        )

        after_value = normalize(
            after_row.get(
                "topic_value",
                ""
            )
        )

        if before_value == after_value:

            status = "MATCH"

            matched += 1

        else:

            status = "FAIL"

            failed += 1

        results.append({

            "topic": topic,
            "before_value": before_value,
            "after_value": after_value,
            "status": status
        })

    return (
        results,
        matched,
        failed
    )