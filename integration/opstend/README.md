# OpsTend integration

**Status: proposed network contract.** No gateway service is implemented, and OpsTend has
not been tested against a NetBird deployment from this repository.

OpsTend manages Linux hosts as cluster nodes. A host outside the home network can use a
VPN that already exists on it: in OpsTend choose **External host → It is already
connected** (`vpn.type: connected` in `opstend apply`) and give the host's VPN address.
OpsTend changes nothing in that VPN. Before the host joins, it checks from the new host that
the cluster port (and, from OpsTend 0.16.2, the web port) of every home node answers, and from
home that the new host answers on its SSH port. It says which direction does not work. The
cluster port from home to the new host cannot be checked then, because nothing listens
there yet: if only that rule is missing, the host joins and then shows as unreachable.

[`network.json`](network.json) lists the only traffic this needs **through the VPN**. The
external host also needs its ordinary internet connection, which these rules neither grant
nor limit: OpsTend releases from GitHub, container images from their registries, operating
system packages, DNS and time. Nothing from home has to be reachable for those.

The ports stay the same for certificate renewal, updates, moving applications and removing
the host again. Removing a host in OpsTend revokes its cluster certificate; delete it from
`opstend-external` as well, because OpsTend does not change your NetBird policies.

## What this means for NetBird

OpsTend nodes are addressed by their **home network addresses**. So the external host has
to reach those addresses, not NetBird addresses of the nodes:

- Declare each OpsTend node as a single-host **resource** (`/32`) of a NetBird network with
  a routing peer at home. Do not add the whole home subnet: this keeps the rule that the
  gateway is not a general router into the network.
- Allow only the ports in `network.json` from the group `opstend-external` to those
  resources.
- The reverse direction needs a way from the nodes to the external host's NetBird address:
  a route on the home router or the nodes towards the routing peer. Check how your NetBird
  version handles masquerading for connections that start at home before relying on it.

## What not to use for this

The planned static WireGuard **infrastructure tunnel** between connector and VPS publishes
declared web services only. It should not carry OpsTend cluster traffic.

OpsTend can also run a WireGuard service of its own for external hosts. There, its hub
firewall limits an external host to exactly these two ports on OpsTend nodes unless a
person allows more. See the [OpsTend operations guide](https://grethel-labs.github.io/opstend/operations.html).
