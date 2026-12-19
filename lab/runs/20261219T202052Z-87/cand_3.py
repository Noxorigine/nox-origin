def solve(line):
    fields = []
    i, n = 0, len(line)
    while True:
        if i < n and line[i] == '"':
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
            # after quoted field must be comma or end
            if i < n and line[i] == ',':
                i += 1
                if i >= n:
                    fields.append('')
                    break
                continue
            else:
                # end of line
                break
        else:
            # unquoted field
            start = i
            while i < n and line[i] != ',':
                i += 1
            fields.append(line[start:i])
            if i < n and line[i] == ',':
                i += 1
                if i >= n:
                    fields.append('')
                    break
                continue
            else:
                break
    # handle empty line case
    if not fields and line == '':
        return [""]
    return fields
