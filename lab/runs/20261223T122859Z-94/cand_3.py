def solve(line: str):
    fields = []
    i = 0
    n = len(line)
    while i <= n:
        if i == n:
            # end of line, add empty field if line ends with comma or line is empty
            if line.endswith(',') or n == 0:
                fields.append('')
            break
        if line[i] == '"':
            # quoted field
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
            # after closing quote, expect comma or end
            if i < n and line[i] == ',':
                i += 1
                if i == n:
                    fields.append('')
            elif i == n:
                break
            else:
                # unexpected character, treat as part of field (non‑RFC but handle gracefully)
                # consume until next comma
                while i < n and line[i] != ',':
                    i += 1
                if i < n and line[i] == ',':
                    i += 1
        else:
            # unquoted field
            start = i
            while i < n and line[i] != ',':
                i += 1
            fields.append(line[start:i])
            if i < n and line[i] == ',':
                i += 1
                if i == n:
                    fields.append('')
    return fields
