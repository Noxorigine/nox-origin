def solve(line: str):
    fields = []
    i, n = 0, len(line)
    while True:
        if i >= n:
            # End of line reached without any more fields
            fields.append("")
            break
        if line[i] == '"':
            # Quoted field
            i += 1
            start = i
            field = []
            while i < n:
                if line[i] == '"':
                    if i + 1 < n and line[i + 1] == '"':
                        field.append('"')
                        i += 2
                    else:
                        i += 1
                        break
                else:
                    field.append(line[i])
                    i += 1
            fields.append(''.join(field))
        else:
            # Unquoted field
            start = i
            while i < n and line[i] != ',':
                i += 1
            fields.append(line[start:i])
        # After a field, expect comma or end
        if i < n and line[i] == ',':
            i += 1
            if i == n:
                # Trailing comma -> empty field
                fields.append("")
                break
            continue
        else:
            # No more commas
            break
    return fields
