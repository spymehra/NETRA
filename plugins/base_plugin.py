class BasePlugin:
    name = "base"

    def run(self, command: str):
        raise NotImplementedError