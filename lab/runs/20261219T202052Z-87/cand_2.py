def solve(line: str):
    fields = []
    i, n = 0, len(line)
    while True:
        if i >= n:
            # end of line, add empty field if line ends with comma or line was empty
            if not fields:
                fields.append("")
            elif line and line[-1] == ',':
                fields.append("")
            break
        if line[i] == '"':
            # quoted field
            i += 1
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
            # after closing quote, expect comma or end
            while i < n and line[i] != ',':
                # consume any stray characters (shouldn't happen per RFC, but ignore)
                i += 1
            fields.append(''.join(field))
        else:
            # unquoted field
            start = i
            while i < n and line[i] != ',':
                i += 1
            fields.append(line[start:i])
        # skip comma separator
        if i < n and line[i] == ',':
            i += 1
            # if comma is last character, loop will add trailing empty field next iteration
            if i >= n:
                fields.append("")
                break
    return fields
