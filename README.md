<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/logo-dark.svg">
  <img src="assets/brand/logo-light.svg" alt="Proposed gateway logo" width="180">
</picture>

# gateway

Deploys secure remote access with NetBird and a separate WireGuard infrastructure tunnel. Provides authenticated device access, constrained network policies, and a path to local services.

[Architecture](docs/architecture.md) · [Quickstart](#quickstart) · [Security](SECURITY.md) · [Contributing](CONTRIBUTING.md)

**Status: initial scaffold.** No deployment or operational service is implemented or tested.

## Purpose and boundaries

NetBird Management, Signal and Relay are planned on the VPS with authentik OIDC. A separate static WireGuard tunnel is initiated by the local connector independently of user login; its private proxy exposes declared web services only, never general home-network routing.

See the [target architecture](docs/architecture.md). Planned upstream projects: NetBird, WireGuard, authentik. Upstream selections and versions are not bundled or pinned here.

## Capabilities and targets

Implemented: local example validation and scaffold checks only. Planned: NetBird access policies, a constrained connector and a separate infrastructure tunnel. No deployment target is currently supported or tested. Planned targets: Linux VPS and local Linux connector VM.

## Quickstart

Requires Python 3.10 or later and a local checkout; no server, credentials, dependencies or network access are needed. From the repository root:

```sh
./bin/service validate --config examples/config.json --format json
./bin/service status --config examples/config.json --format json
python3 -m unittest discover -s tests
```

The example configuration is [examples/config.json](examples/config.json); it contains no secrets. Validation checks the narrow example shape only and does not establish deployment readiness.

## Security model

Secret values must be resolved from protected references at runtime, never stored in Git, logs, cloud-init, images or IaC state. Publishing services requires explicit approval. No firewall or network policy is configured by this scaffold. See [security reporting](SECURITY.md).

## Documentation and related projects

[Architecture source and export](docs/architecture.md) · [Branding](docs/branding.md) · [Operations](docs/operations/README.md) · [Service contract](docs/contract.md) · [OpsTend integration](integration/opstend/README.md)

Related: [identity](https://github.com/grethel-labs/identity) · [edge](https://github.com/grethel-labs/edge) · [workstation](https://github.com/grethel-labs/workstation) · [OpsTend](https://github.com/grethel-labs/opstend). Their future integration is not implemented here.

## Development and license

Follow [AGENTS.md](AGENTS.md) and [CONTRIBUTING.md](CONTRIBUTING.md). Own project code is [Apache-2.0](LICENSE), a [new project decision](docs/adr/0001-license.md); upstream licenses and brand rights remain separate.

> **AI assistance notice:** this initial scaffold was created with substantial AI assistance. Review it before relying on it; it is not production-ready.
