from plugins.base_plugin import BasePlugin
import os

class ReconPlugin(BasePlugin):
    name = "recon"

    def run(self, command: str):
        if "scan" in command.lower():
            try:
                target = command.split()[-1]
                os.system(f"nmap -F {target}")
                return f"Scanning {target} (check terminal for results)"
            except Exception as e:
                return f"Scan error: {str(e)}"

        return None