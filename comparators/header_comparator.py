from utils.normalizer import normalize


def compare_header(
    before_data,
    after_data
):

    results = []

    matched = 0
    failed = 0
    missed = 0

    topics = (
        set(before_data.keys()) |
        set(after_data.keys())
    )

    for topic in topics:

        before_value = normalize(
            before_data.get(topic, "")
        )

        after_value = normalize(
            after_data.get(topic, "")
        )

        if before_value and not after_value:

            status = "MISSED"

            missed += 1

        elif before_value == after_value:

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
        failed,
        missed
    )