<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/logo-dark.svg">
    <img src="assets/brand/logo-light.svg" alt="gateway by Grethel Labs" width="316">
  </picture>
</p>

<p align="center"><b>Remote access for a fleet run by OpsTend, with NetBird (WireGuard).</b></p>

Remote access here means authenticated access for people and devices to declared hosts
and ports – not a general route into a local network. Today this repository holds the
**network contract** for an OpsTend host that reaches home through a NetBird VPN, and a
scaffold of the service contract.

**Status: scaffold.** Nothing is deployed by this repository. No service and no OpsTend
adapter exist. The network contract has not been tested against a NetBird deployment.

[Network contract](integration/opstend/README.md) · [Service contract](docs/contract.md) · [Security](SECURITY.md) · [Contributing](CONTRIBUTING.md)

## The network contract

OpsTend can manage a host outside the home network that is already in a VPN of yours
(**External host → It is already connected**, `vpn.type: connected`). OpsTend changes
nothing in that VPN. [`network.json`](integration/opstend/network.json) lists the only
traffic this needs through the VPN:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/network-contract-dark.svg">
  <img src="docs/diagrams/network-contract-light.svg" alt="The external host reaches the OpsTend nodes at home through a NetBird routing peer on 8443 and 47471; the nodes reach it on 22 once and on 47471; nothing else at home is routed">
</picture>

| From | To | Port | Purpose |
| --- | --- | --- | --- |
| `opstend-nodes` | `opstend-external` | 22/tcp | install OpsTend once (only while adding the host) |
| `opstend-external` | `opstend-nodes` | 8443/tcp | enroll with a one-time connection code |
| `opstend-external` | `opstend-nodes` | 47471/tcp | cluster traffic over mutual TLS |
| `opstend-nodes` | `opstend-external` | 47471/tcp | cluster traffic over mutual TLS |

The external host keeps its own internet connection for OpsTend releases, container
images, operating system packages, DNS and time; these rules neither grant nor limit it.

## How a host joins

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/join-dark.svg">
  <img src="docs/diagrams/join-light.svg" alt="OpsTend checks both directions, installs over SSH once, the host enrolls on 8443 and then speaks mutual TLS on 47471">
</picture>

Before the host joins, OpsTend checks both directions and says which one does not work.
The cluster port from home to the new host cannot be checked then, because nothing
listens there yet. Details: [integration/opstend/README.md](integration/opstend/README.md).

## In NetBird

- Declare each OpsTend node as a single-host **resource** (`/32`) of a NetBird network
  with a routing peer at home – not the whole home subnet.
- Allow only the ports above from the group `opstend-external` to those resources.
- The way back needs a route from the nodes to the external host's NetBird address
  through the routing peer.
- Removing a host in OpsTend revokes its cluster certificate; remove it from
  `opstend-external` too, because OpsTend does not change NetBird policies.

## In an OpsTend fleet

OpsTend calls this the **Remote access (VPN)** slot. When OpsTend runs its own WireGuard
service, that fills the slot; when external hosts are connected through a VPN you run,
OpsTend reports exactly that. This repository has no adapter, so OpsTend does not install
or manage NetBird from here.

## Run it

**With OpsTend:** not possible; there is no adapter.

**By hand** (Python 3.10+, no dependencies, no network access):

```sh
./bin/service validate --config examples/config.json --format json
./bin/service status --config examples/config.json --format json
python3 -m unittest discover -s tests
```

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/service-contract-dark.svg">
  <img src="docs/diagrams/service-contract-light.svg" alt="validate and status answer with exit code 0, every other operation with not_implemented and exit code 3, an invalid configuration with exit code 2">
</picture>

The only accepted configuration is the [example](examples/config.json)
(`{"service": "gateway", "environment": "example"}`, described by
[config/schema.json](config/schema.json)); it holds no secrets. Validation checks that
shape and nothing about a deployment.

## Security

- The contract is a closed list: `tests/test_opstend_contract.py` fails if `network.json`
  allows a connection beyond the four above, a policy without ports, or a group that is
  not declared.
- The contract makes only the OpsTend node addresses reachable through the VPN, not the
  rest of the home network. Cluster traffic is mutual TLS; enrollment needs a one-time
  code.
- `bin/service` reads one local file, opens no connection and prints no configuration
  content.
- Rules for this repository ([AGENTS.md](AGENTS.md)): secrets only from protected
  references at runtime, never in Git, logs, cloud-init, images or IaC state; no service
  published without explicit approval.

## Tests

| Check | What it proves |
| --- | --- |
| `tests/test_opstend_contract.py` | the network contract allows exactly the listed connections |
| `tests/test_scaffold.py` | the service contract and its exit codes |
| `tests/test_diagrams.py` | the diagrams match their sources |

CI runs `python3 -m unittest discover -s tests` on every push and pull request.

## Diagrams

PlantUML in [`docs/diagrams/`](docs/diagrams/), drawn with
[excaliplant](https://github.com/grethel-labs/excaliplant) in the Grethel Labs light and
dark themes. After changing a source, run `scripts/render-diagrams.sh` (Node.js 20+) and
commit the result.

## Related

[identity](https://github.com/grethel-labs/identity) · [workstation](https://github.com/grethel-labs/workstation) · [OpsTend](https://github.com/grethel-labs/opstend). No integration with them is implemented here.

## License

Own code: [Apache-2.0](LICENSE) ([decision](docs/adr/0001-license.md)). No upstream
software is bundled or pinned; upstream licences and brand rights stay separate. Logo:
[docs/branding.md](docs/branding.md).

> **AI assistance notice:** created with substantial AI assistance. Review it before
> relying on it; it is not production-ready.
