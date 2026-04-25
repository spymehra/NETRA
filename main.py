from core.brain import think
from core.guard import is_sensitive
from plugins.recon_plugin import ReconPlugin
from plugins.analyzer_plugin import AnalyzerPlugin
from plugins.burp_analyzer import BurpAnalyzerPlugin

plugins = [ReconPlugin(), AnalyzerPlugin(), BurpAnalyzerPlugin()]

def handle_command(command):
    if is_sensitive(command):
        return "Restricted command."

    for plugin in plugins:
        result = plugin.run(command)
        if result:
            return result

    return think(command)


if __name__ == "__main__":
    print("NETRA Activated 🔥")

    while True:
        cmd = input(">> ")
        response = handle_command(cmd)
        print("NETRA:", response)