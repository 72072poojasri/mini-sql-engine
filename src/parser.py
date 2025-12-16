import re

def parse_query(query):
    query = query.strip().rstrip(";")

    select_match = re.search(r"select (.+?) from", query, re.I)
    from_match = re.search(r"from (\w+)", query, re.I)
    where_match = re.search(r"where (.+)", query, re.I)

    if not select_match or not from_match:
        raise ValueError("Invalid SQL syntax")

    select_part = select_match.group(1).strip()
    from_table = from_match.group(1).strip()

    where_clause = None
    if where_match:
        condition = where_match.group(1).strip()
        col, op, val = re.split(r"\s*(=|!=|>=|<=|>|<)\s*", condition)
        val = val.strip("'\"")
        where_clause = {
            "column": col,
            "operator": op,
            "value": val
        }

    return {
        "select": select_part,
        "from": from_table,
        "where": where_clause
    }
