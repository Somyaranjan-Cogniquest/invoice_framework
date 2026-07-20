def calculate_precision(
    matched,
    failed
):

    if matched + failed == 0:
        return 0

    return round(
        matched / (matched + failed),
        2
    )


def calculate_recall(
    matched,
    missed
):

    if matched + missed == 0:
        return 0

    return round(
        matched / (matched + missed),
        2
    )