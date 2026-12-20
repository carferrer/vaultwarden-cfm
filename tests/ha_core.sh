#!/usr/bin/env bash
# Run only disposable containers. No published ports, external network or host data.
set -euo pipefail

addon=$(docker run -d --network none \
    --sysctl net.ipv6.conf.all.disable_ipv6=0 \
    --sysctl net.ipv6.conf.lo.disable_ipv6=0 \
    --volume "${PWD}/tests:/tests:ro" --workdir /tests \
    --entrypoint python3 "${TEST_IMAGE:?}" -c '
from pathlib import Path
import signal
from test_admin_access import AdminIntegration

AdminIntegration.setUpClass()
AdminIntegration.configure(networks=["192.0.2.0/24"])
Path("/tmp/ready").touch()
signal.pause()
')
trap 'docker logs "$addon"; docker rm -fv "$addon" >/dev/null' EXIT

for attempt in {1..60}; do
    if docker exec "$addon" test -f /tmp/ready; then
        break
    fi
    sleep 1
done
docker exec "$addon" test -f /tmp/ready

docker run --rm --network "container:${addon}" \
    --volume "${PWD}/tests:/tests:ro" --entrypoint python3 \
    "${HA_IMAGE:?}" /tests/ha_core.py
