from plugins.base_plugin import BasePlugin

class BurpAnalyzerPlugin(BasePlugin):
    name = "burp"

    def run(self, command: str):
        if "request" in command.lower():
            return "Paste request analysis coming soon..."

        return None