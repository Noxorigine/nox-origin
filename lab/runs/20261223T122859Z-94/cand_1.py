def solve(line):
    fields = []
    i, n = 0, len(line)
    while True:
        if i >= n:
            # End of line reached without a field (possible empty line)
            fields.append("")
            break
        if line[i] == '"':
            # Quoted field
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
            # After quoted field must be comma or end
            if i < n and line[i] == ',':
                i += 1
                if i == n:
                    # trailing empty field after comma
                    fields.append("")
                    break
                continue
            else:
                # End of line
                break
        else:
            # Unquoted field
            start = i
            while i < n and line[i] != ',':
                i += 1
            fields.append(line[start:i])
            if i < n and line[i] == ',':
                i += 1
                if i == n:
                    # trailing empty field after comma
                    fields.append("")
                    break
                continue
            else:
                # End of line
                break
    return fields
