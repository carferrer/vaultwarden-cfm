// Offline checks for the exact Dockerfile and workflow inputs consumed by Renovate.
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const config = require("../renovate.json");
const dockerfile = readFileSync("Dockerfile", "utf8");

assert.match(dockerfile, /^FROM vaultwarden\/server:\d+\.\d+\.\d+ AS vaultwarden$/m);
assert.ok(!config.customManagers.some(manager => manager.depNameTemplate === "vaultwarden/server"));

const deb = config.customManagers.find(manager => manager.datasourceTemplate === "deb");
const packages = deb.matchStrings.flatMap(pattern => [...dockerfile.matchAll(new RegExp(pattern, "g"))]);
const logrotate = packages.filter(match => match.groups.package === "logrotate");
assert.equal(logrotate.length, 1);
const [pin] = logrotate;
assert.match(pin.groups.currentValue, /^\d[\w.+:~-]*$/);
assert.equal(pin[0].replace(pin.groups.currentValue, "99.0-1"), "'logrotate=99.0-1*'");

const builder = config.packageRules.find(rule =>
  rule.matchManagers?.includes("github-actions") &&
  rule.matchPackageNames?.includes("home-assistant/builder")
);
assert.ok(builder.versioning.startsWith("regex:"));
const calver = new RegExp(builder.versioning.slice("regex:".length));
assert.equal(Number(calver.exec("2026.09.0").groups.minor), 9);
assert.equal(Number(calver.exec("2026.12.0").groups.minor), 12);
assert.ok(!calver.test("2026.12.0-beta.1"));
for (const name of ["builder", "ci"]) {
  const commands = readFileSync(".github/workflows/" + name + ".yaml", "utf8")
    .split("\n").filter(line => line.includes("uses: home-assistant/builder/"));
  assert.ok(commands.length > 0);
  for (const command of commands) {
    const [, version] = command.match(/@[0-9a-f]{40}\s+#\s+(\S+)\s*$/);
    assert.match(version, calver);
  }
}
