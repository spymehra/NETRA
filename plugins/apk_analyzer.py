import zipfile, re

def analyze_apk(path):
    with zipfile.ZipFile(path, 'r') as apk:
        files = apk.namelist()

        result = "[APK ANALYSIS]\n"
        result += f"Files: {len(files)}\n"

        if "AndroidManifest.xml" in files:
            result += "[+] Manifest found\n"

        secrets = []
        for f in files[:10]:
            if f.endswith(".dex") or f.endswith(".xml"):
                data = apk.read(f)
                text = str(data)

                for keyword in ["api_key", "token", "secret"]:
                    if keyword in text:
                        secrets.append(keyword)

        if secrets:
            result += f"[!] Secrets found: {set(secrets)}\n"

        return result