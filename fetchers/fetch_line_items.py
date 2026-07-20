def fetch_line_items(
    cursor,
    doc_id,
    header
):

    sql = '''
    SELECT *
    FROM kv_extract_grid
    WHERE doc_id=%s
    AND header=%s
    '''

    cursor.execute(
        sql,
        (doc_id, header)
    )

    rows = cursor.fetchall()

    columns = [
        desc[0]
        for desc in cursor.description
    ]

    result = []

    for row in rows:

        result.append(
            dict(zip(columns, row))
        )

    return result