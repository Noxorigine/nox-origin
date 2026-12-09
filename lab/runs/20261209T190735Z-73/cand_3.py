def solve(line):
    fields = []
    i, n = 0, len(line)
    while True:
        if i >= n:
            # End of line, add empty field if line ends with comma or line is empty
            if line.endswith(',') or n == 0:
                fields.append('')
            break
        if line[i] == '"':
            # quoted field
            i += 1
            start = i
            field_chars = []
            while i < n:
                if line[i] == '"':
                    if i + 1 < n and line[i + 1] == '"':
                        field_chars.append('"')
                        i += 2
                    else:
                        i += 1
                        break
                else:
                    field_chars.append(line[i])
                    i += 1
            fields.append(''.join(field_chars))
            # after closing quote, expect comma or end
            if i < n and line[i] == ',':
                i += 1
                if i >= n:
                    # trailing comma -> empty field will be added in next loop iteration
                    continue
            elif i < n:
                # any other character after closing quote is part of malformed CSV, treat as literal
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
                if i >= n:
                    # trailing comma -> empty field will be added in next loop iteration
                    continue
    return fields
