"""Exercise the disposable add-on from the official Home Assistant Core image."""

from tempfile import TemporaryDirectory
import unittest


class CoreSmokeTest(unittest.IsolatedAsyncioTestCase):
    async def test_vaultwarden_through_nginx(self):
        from homeassistant import bootstrap, loader
        from homeassistant.const import __version__
        from homeassistant.core import HomeAssistant

        print(f"Home Assistant Core {__version__}")
        self.assertTrue(__version__.startswith("2026.12."))
        config_dir = self.enterContext(TemporaryDirectory())
        hass = HomeAssistant(config_dir)
        self.addAsyncCleanup(hass.async_stop, force=True)
        loader.async_setup(hass)
        hass.config.skip_pip = True

        # Docker shares only the isolated loopback network with the test add-on.
        commands = {
            "vault_config": {"url": "http://127.0.0.1:7277/api/config"},
            "vault_admin": {"url": "http://127.0.0.1:7277/admin"},
        }
        config = {"rest_command": commands}
        self.assertIsNotNone(await bootstrap.async_from_config_dict(config, hass))
        await hass.async_start()

        async def request(name):
            return await hass.services.async_call(
                "rest_command", name, {}, blocking=True, return_response=True
            )

        public = await request("vault_config")
        self.assertEqual(public["status"], 200)
        self.assertIn("version", public["content"])
        self.assertEqual((await request("vault_admin"))["status"], 403)


if __name__ == "__main__":
    unittest.main(verbosity=2)
