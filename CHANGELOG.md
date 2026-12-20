# Versión 2026.12.20 (2026-12-20)

## Novedades

- [Vaultwarden 1.38.0](https://github.com/dani-garcia/vaultwarden/releases/tag/1.38.0) corrige dos problemas de seguridad relacionados con los cambios de rol en el panel de administración y la inscripción en la recuperación de cuentas. Incluye la bóveda web 2026.11.5, compatibilidad con el cifrado V2 y acceso con llaves de paso. [PR #46](https://github.com/carferrer/vaultwarden-cfm/pull/46)
- Renovate reconoce las versiones de Vaultwarden, Home Assistant Builder y logrotate. Las pruebas de ambas arquitecturas incluyen una comprobación con Home Assistant Core 2026.12.3. [PR #45](https://github.com/carferrer/vaultwarden-cfm/pull/45)

## Antes de actualizar

- Guarda una copia de seguridad reciente. Las cuentas nuevas y las que usen cifrado V2 necesitan clientes Bitwarden 2026.10.1 o posteriores. Los clientes 2026.12.0 o posteriores requieren Vaultwarden 1.38.0.
- En organizaciones, habilitar la política de restablecimiento de contraseñas requiere por defecto la política de organización única.
- **ARM64 con páginas de memoria de 16 KiB**. Se ha notificado un [fallo de arranque](https://github.com/dani-garcia/vaultwarden/issues/8116) en estos sistemas. Revisa la incidencia antes de actualizar en ese entorno.

[Comparar con la versión 2026.12.01](https://github.com/carferrer/vaultwarden-cfm/compare/2026.12.01...2026.12.20)

# Versión 2026.12.01 (2026-12-03)

## What's Changed
* ⬆️ Update Debian packages by @renovate[bot] in https://github.com/carferrer/vaultwarden-cfm/pull/42
* ⬆️ Update Debian base to 9.6.0 and Nginx to deb13u12 by @renovate[bot] in https://github.com/carferrer/vaultwarden-cfm/pull/43


**Full Changelog**: https://github.com/carferrer/vaultwarden-cfm/compare/2026.11.05...2026.12.01

# Versión 2026.11.05 (2026-11-19)

## What's Changed
* Update Nginx to deb13u11 for November security fixes by @carferrer in https://github.com/carferrer/vaultwarden-cfm/pull/40


**Full Changelog**: https://github.com/carferrer/vaultwarden-cfm/compare/2026.11.04...2026.11.05

# Versión 2026.11.04 (2026-11-19)

## What's Changed
* Add configurable network restriction for the admin panel by @carferrer in https://github.com/carferrer/vaultwarden-cfm/pull/38


**Full Changelog**: https://github.com/carferrer/vaultwarden-cfm/compare/2026.11.03...2026.11.04

# Versión 2026.11.03 (2026-11-19)

## What's Changed
* Fix Nginx warning for certificates without OCSP support by @carferrer in https://github.com/carferrer/vaultwarden-cfm/pull/36


**Full Changelog**: https://github.com/carferrer/vaultwarden-cfm/compare/2026.11.02...2026.11.03

# Versión 2026.11.02 (2026-11-19)

## What's Changed
* ⬆️ Update ghcr.io/hassio-addons/debian-base Docker tag to v9.5.2 by @renovate[bot] in https://github.com/carferrer/vaultwarden-cfm/pull/33
* WIP: optional Fail2ban IP bans through bundled Nginx by @carferrer in https://github.com/carferrer/vaultwarden-cfm/pull/34


**Full Changelog**: https://github.com/carferrer/vaultwarden-cfm/compare/2026.11.01...2026.11.02

# Versión 2026.11.01 (2026-11-02)

## What's Changed
* ⬆️ Update vaultwarden/server Docker tag to v1.37.5 by @renovate[bot] in https://github.com/carferrer/vaultwarden-cfm/pull/31


**Full Changelog**: https://github.com/carferrer/vaultwarden-cfm/compare/2026.10.02...2026.11.01

# Versión 2026.10.02 (2026-10-28)

## What's Changed
* Update README.md by @carferrer in https://github.com/carferrer/vaultwarden-cfm/pull/27
* ⬆️ Update ghcr.io/hassio-addons/debian-base Docker tag to v9.5.1 by @renovate[bot] in https://github.com/carferrer/vaultwarden-cfm/pull/28
* Update nginx version in Dockerfile by @carferrer in https://github.com/carferrer/vaultwarden-cfm/pull/29


**Full Changelog**: https://github.com/carferrer/vaultwarden-cfm/compare/2026.10.01...2026.10.02

# Versión 2026.10.01 (2026-10-08)

## What's Changed
* ci: trigger Docker build after publishing release by @carferrer in https://github.com/carferrer/vaultwarden-cfm/pull/22
* Update nginx version in Dockerfile by @carferrer in https://github.com/carferrer/vaultwarden-cfm/pull/25
* ⬆️ Update vaultwarden/server Docker tag to v1.37.4 by @renovate[bot] in https://github.com/carferrer/vaultwarden-cfm/pull/24
* ⬆️ Update ghcr.io/hassio-addons/debian-base Docker tag to v9.5.0 by @renovate[bot] in https://github.com/carferrer/vaultwarden-cfm/pull/23


**Full Changelog**: https://github.com/carferrer/vaultwarden-cfm/compare/2026.09.02...2026.10.01

# Versión 2026.09.02 (2026-09-15)

## What's Changed
* ci: create changelog updates through pull requests by @carferrer in https://github.com/carferrer/vaultwarden-cfm/pull/15
* Update README.md by @carferrer in https://github.com/carferrer/vaultwarden-cfm/pull/16
* ci: prepare releases before publishing by @carferrer in https://github.com/carferrer/vaultwarden-cfm/pull/17
* ci: generate release notes automatically by @carferrer in https://github.com/carferrer/vaultwarden-cfm/pull/19


**Full Changelog**: https://github.com/carferrer/vaultwarden-cfm/compare/2026.08.07...2026.09.02

