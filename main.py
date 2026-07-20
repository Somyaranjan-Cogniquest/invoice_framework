import pandas as pd

from config.config import (
    BEFORE_DB,
    PROD_DB
)

from db.db_helper import (
    get_connection
)

from fetchers.fetch_header import (
    fetch_header_data
)

from fetchers.fetch_line_items import (
    fetch_line_items
)

from comparators.header_comparator import (
    compare_header
)

from comparators.lineitem_comparator import (
    compare_line_items
)

from comparators.metrics import (
    calculate_precision,
    calculate_recall
)

from reports.excel_report import (
    generate_excel_report
)


before_conn, before_cursor = (
    get_connection(BEFORE_DB)
)

after_conn, after_cursor = (
    get_connection(PROD_DB)
)


HEADERS = [
    f"Line Item Group {i}"
    for i in range(1, 50)
]


# =========================
# DOC ID RANGE
# =========================

start_doc_id = 63313
end_doc_id = 63412

doc_ids = range(
    start_doc_id,
    end_doc_id + 1
)

detailed_rows = []
summary_rows = []


for doc_id in doc_ids:

    print(f"Processing: {doc_id}")

    # HEADER FETCH

    before_header = fetch_header_data(
        before_cursor,
        doc_id
    )

    after_header = fetch_header_data(
        after_cursor,
        doc_id
    )

    # HEADER COMPARE

    (
        header_results,
        matched,
        failed,
        missed
    ) = compare_header(
        before_header,
        after_header
    )

    for result in header_results:

        result["doc_id"] = doc_id

        result["section"] = "HEADER"

        detailed_rows.append(result)

    # LINE ITEMS

    li_matched = 0
    li_failed = 0

    for header in HEADERS:

        before_li = fetch_line_items(
            before_cursor,
            doc_id,
            header
        )

        after_li = fetch_line_items(
            after_cursor,
            doc_id,
            header
        )

        if not before_li and not after_li:
            continue

        (
            li_results,
            m,
            f
        ) = compare_line_items(
            before_li,
            after_li
        )

        li_matched += m
        li_failed += f

        for result in li_results:

            result["doc_id"] = doc_id

            result["section"] = header

            detailed_rows.append(result)

    total_matched = (
        matched + li_matched
    )

    total_failed = (
        failed + li_failed
    )

    precision = calculate_precision(
        total_matched,
        total_failed
    )

    recall = calculate_recall(
        total_matched,
        missed
    )

    status = (
        "PASS"
        if total_failed == 0
        else "FAIL"
    )

    summary_rows.append({

        "doc_id": doc_id,
        "matched": total_matched,
        "failed": total_failed,
        "missed": missed,
        "precision": precision,
        "recall": recall,
        "status": status
    })


generate_excel_report(

    detailed_rows,
    summary_rows

)

print("Framework Execution Completed")

#python main.py