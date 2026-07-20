def fetch_header_data(cursor, doc_id):

    sql = '''
    SELECT topic, topic_value
    FROM kvextract
    WHERE doc_id=%s
    '''

    cursor.execute(sql, (doc_id,))

    rows = cursor.fetchall()

    data = {}

    for topic, value in rows:

        data[topic] = value or ""

    return data