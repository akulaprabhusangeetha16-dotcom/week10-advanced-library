# 🧠 METACLASS: Class Registry System

class RegistryMeta(type):
    registry = {}

    def __new__(cls, name, bases, dct):
        new_class = super().__new__(cls, name, bases, dct)

        # Avoid registering base class
        if name != "BasePlugin":
            cls.registry[name] = new_class

        return new_class


# 🔌 BASE CLASS USING METACLASS
class BasePlugin(metaclass=RegistryMeta):
    def run(self):
        raise NotImplementedError("Plugins must implement run()")


# 🎯 EXAMPLE PLUGINS
class PluginA(BasePlugin):
    def run(self):
        return "Plugin A executed"


class PluginB(BasePlugin):
    def run(self):
        return "Plugin B executed"


# 🔍 UTILITY FUNCTION
def get_plugins():
    return RegistryMeta.registry