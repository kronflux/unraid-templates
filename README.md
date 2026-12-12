<p align="center">
  <img src="images/repository-icon.svg" width="96" alt="">
</p>

<h1 align="center">Unraid Templates</h1>

<p align="center">
  Docker templates for <a href="https://unraid.net/community/apps">Unraid Community Apps</a>, maintained by kronflux.
</p>

<p align="center">
  <a href="https://github.com/kronflux/unraid-templates/actions/workflows/validate.yml"><img src="https://github.com/kronflux/unraid-templates/actions/workflows/validate.yml/badge.svg" alt="Validate templates"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/kronflux/unraid-templates" alt="License"></a>
</p>

## Applications

| | Application | Description | Links |
|:-:|---|---|---|
| <img src="images/trawl.png" width="48" alt="Trawl"> | **Trawl** | Self-hosted web scraping engine and FlareSolverr / Byparr drop-in replacement. Solves Cloudflare, Turnstile, reCAPTCHA, hCaptcha and GeeTest challenges for Prowlarr, Jackett and the *arr stack. | [Template](templates/trawl.xml) · [Setup notes](docs/trawl.md) · [Docs](https://docs.trawltools.com) · [Image](https://github.com/germondai/trawl/pkgs/container/trawl) · [Project](https://github.com/germondai/trawl) |
| <img src="images/unifi-os-server.png" width="48" alt="UniFi OS Server"> | **UniFi OS Server** | Ubiquiti's self-hosted platform for managing UniFi devices, running the UniFi Network application and its databases in one container. | [Template](templates/unifi-os-server.xml) · [Image](https://github.com/kronflux/docker-unifi-os-server/pkgs/container/unifi-os-server) · [Project](https://github.com/kronflux/docker-unifi-os-server) |

## Installation

1. Open the **Apps** tab on your Unraid server.
2. Search for the application by name.
3. Select **Install**, review the settings and select **Apply**.

Each template documents its settings in the Unraid template editor. Read the setup notes or the project link above before the first start, because some applications need a value set before they run.

## Support

- **Application problems**: use the issue tracker of the application's project.
- **Template problems** (a wrong default, a missing setting, a broken link): [open an issue](https://github.com/kronflux/unraid-templates/issues) in this repository.

## Repository layout

| Path | Contents |
|---|---|
| `templates/` | One Unraid Docker template per application. |
| `images/` | One logo per template, referenced by the template's `Icon`. |
| `docs/` | Setup and upgrade notes for templates that need more than their descriptions. |
| `ca_profile.xml` | The repository profile shown in Community Apps. |
| `.github/` | The validation script and the workflow that runs it. |

## Validation

Every push and pull request runs a check that each template is well-formed XML, carries the fields Community Apps requires, points its `TemplateURL` at its own raw URL in this repository and points its `Icon` at a logo that exists in `images/`. Run it locally with Python 3.10 or later:

```sh
python .github/scripts/check_templates.py
```

## License

The templates in this repository are released under the [MIT License](LICENSE). Each application keeps its own license. This repository is not affiliated with the authors of the applications it packages, and UniFi OS Server is not supported by Ubiquiti.
