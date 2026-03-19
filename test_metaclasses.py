from src.my_advanced_lib.core.metaclasses import get_plugins


def test_plugins_registered():
    plugins = get_plugins()

    assert "PluginA" in plugins
    assert "PluginB" in plugins