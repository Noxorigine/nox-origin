def solve(line: str):
    fields = []
    i, n = 0, len(line)
    while True:
        if i < n and line[i] == '"':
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
            start = i
            while i < n and line[i] != ',':
                i += 1
            fields.append(line[start:i])
        if i >= n:
            break
        # skip comma
        i += 1
        # if line ends with a comma, add empty field on next loop iteration
        if i > n:
            fields.append('')
            break
    # Handle special case: empty line should produce [""]
    if n == 0:
        return [""]
    return fields
