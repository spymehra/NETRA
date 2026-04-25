from plugins.base_plugin import BasePlugin

class AnalyzerPlugin(BasePlugin):
    name = "analyzer"

    def run(self, command: str):
        if "analyze" in command.lower():
            return "Basic analysis started..."

        return None