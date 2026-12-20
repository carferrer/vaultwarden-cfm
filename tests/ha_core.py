"""Exercise the disposable add-on from the official Home Assistant Core image."""

import logging
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch


class CoreSmokeTest(unittest.IsolatedAsyncioTestCase):
    async def test_vaultwarden_through_nginx(self):
        from zeroconf import IPVersion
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
        # Core's HTTP resolver initializes mDNS. There is no default multicast
        # route with --network none, so bind the real Zeroconf socket to lo.
        self.enterContext(patch(
            "homeassistant.components.zeroconf._async_get_zc_args",
            return_value={"interfaces": ["127.0.0.1"], "ip_version": IPVersion.V4Only},
        ))
        commands = {
            "vault_config": {"url": "http://127.0.0.1:7277/api/config"},
            "vault_admin": {"url": "http://127.0.0.1:7277/admin"},
        }
        config = {"rest_command": commands}
        self.assertIsNotNone(await bootstrap.async_from_config_dict(config, hass))
        await hass.async_start()
        self.assertIn("rest_command", hass.config.components)

        async def request(name):
            return await hass.services.async_call(
                "rest_command", name, {}, blocking=True, return_response=True
            )

        public = await request("vault_config")
        self.assertEqual(public["status"], 200)
        self.assertIn("version", public["content"])
        self.assertEqual((await request("vault_admin"))["status"], 403)


if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING)
    unittest.main(verbosity=2)
