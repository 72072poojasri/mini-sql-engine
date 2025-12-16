def apply_where(data, where):
    if not where:
        return data

    col = where["column"]
    op = where["operator"]
    val = where["value"]

    result = []

    for row in data:
        if col not in row:
            raise ValueError(f"Column '{col}' not found")

        cell = row[col]

        try:
            cell_val = float(cell)
            val = float(val)
        except:
            cell_val = cell

        if op == "=" and cell_val == val:
            result.append(row)
        elif op == "!=" and cell_val != val:
            result.append(row)
        elif op == ">" and cell_val > val:
            result.append(row)
        elif op == "<" and cell_val < val:
            result.append(row)
        elif op == ">=" and cell_val >= val:
            result.append(row)
        elif op == "<=" and cell_val <= val:
            result.append(row)

    return result


def execute_query(data, query):
    select = query["select"]
    where = query["where"]

    filtered = apply_where(data, where)

    # COUNT
    if select.lower().startswith("count"):
        if select == "count(*)":
            return [{"count": len(filtered)}]
        else:
            col = select[6:-1]
            count = sum(1 for row in filtered if row.get(col))
            return [{"count": count}]

    # SELECT *
    if select == "*":
        return filtered

    # SELECT specific columns
    columns = [c.strip() for c in select.split(",")]
    result = []

    for row in filtered:
        new_row = {}
        for col in columns:
            if col not in row:
                raise ValueError(f"Column '{col}' not found")
            new_row[col] = row[col]
        result.append(new_row)

    return result
