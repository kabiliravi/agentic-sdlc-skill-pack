
## Cluster readiness

- Confirm product and topology first. For MySQL distinguish InnoDB Cluster, NDB Cluster and replication.
- Inventory each node separately by role. Check host identity, supported versions, package state,
  service health, storage, existing data, DNS, time, connectivity, TLS and least privilege.
- Check membership, unique IDs, quorum and replication state before bootstrap or join.
  Treat unknown or unreachable members as unresolved. Never bootstrap over existing data.
- Review backup restoration, outage impact, failure domains and rollback limits before approval.
- Verify membership and replication after each change. Stop on partial success and reconcile
  before retry. Test failover only with explicit approval in a suitable environment.
