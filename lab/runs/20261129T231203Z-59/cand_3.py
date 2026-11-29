def solve(line: str):
    fields = []
    i, n = 0, len(line)
    while i <= n:
        if i == n:
            # end of line reached, add empty field if line ends with comma or line is empty
            fields.append("")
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
            # after closing quote expect comma or end
            if i < n and line[i] == ',':
                i += 1
                if i == n:
                    # trailing comma leads to empty field next iteration
                    continue
            else:
                # end of line
                if i == n:
                    break
                # any other char is illegal per RFC but treat as part of field
                # consume until comma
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
                    # trailing comma will cause an empty field on next loop
                    continue
    return fields
