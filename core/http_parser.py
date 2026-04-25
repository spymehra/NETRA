def parse_http_request(raw):
    lines = raw.split("\n")
    method, path, _ = lines[0].split()

    headers = {}
    body = ""

    for line in lines[1:]:
        if ":" in line:
            k, v = line.split(":", 1)
            headers[k.strip()] = v.strip()
        elif line.strip() == "":
            body = "\n".join(lines[lines.index(line)+1:])
            break

    return {"method": method, "path": path, "headers": headers, "body": body}