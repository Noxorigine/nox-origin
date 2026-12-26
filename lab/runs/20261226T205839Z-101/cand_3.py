def solve(line: str):
    fields = []
    i, n = 0, len(line)
    while True:
        if i >= n:
            # end of line reached, add empty field if line ends with comma or line is empty
            if line.endswith(',') or n == 0:
                fields.append('')
            break
        if line[i] == '"':
            # quoted field
            i += 1
            start = i
            field = ''
            while i < n:
                if line[i] == '"':
                    if i + 1 < n and line[i + 1] == '"':
                        field += line[start:i] + '"'
                        i += 2
                        start = i
                    else:
                        field += line[start:i]
                        i += 1
                        break
                else:
                    i += 1
            else:
                # reached end without closing quote
                field += line[start:i]
            fields.append(field)
            # after quoted field expect comma or end
            if i < n and line[i] == ',':
                i += 1
                continue
            else:
                # no more data
                if i == n and line.endswith(','):
                    fields.append('')
                break
        else:
            # unquoted field
            start = i
            while i < n and line[i] != ',':
                i += 1
            fields.append(line[start:i])
            if i < n and line[i] == ',':
                i += 1
                continue
            else:
                # end of line
                if i == n and line.endswith(','):
                    fields.append('')
                break
    return fields
