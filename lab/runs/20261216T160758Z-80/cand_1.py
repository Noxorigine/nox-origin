def solve(line: str):
    fields = []
    i, n = 0, len(line)
    while i <= n:
        if i == n:
            # end of line, add empty field if line ends with comma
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
                    # trailing empty after comma will be handled by next loop iteration
                    continue
            elif i == n:
                # end of line
                break
            else:
                # malformed but treat rest as part of field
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
                    # trailing empty field will be added in next loop iteration
                    continue
    # Adjust for case of empty input line
    if len(line) == 0:
        return [""]
    # Remove the extra empty field added when line ends with comma
    if line.endswith(',') and fields and fields[-1] == "":
        # keep the trailing empty as required; no change
        pass
    return fields
