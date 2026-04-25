from plugins.base_plugin import BasePlugin
from core.vuln_scanner import scan_target

class VulnPlugin(BasePlugin):

    def run(self, command: str):
        if command.lower().startswith("vuln"):
            target = command.split()[-1]
            result = scan_target(target)

            return "\n".join(result)

        return None