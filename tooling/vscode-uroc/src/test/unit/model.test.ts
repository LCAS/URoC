import { strict as assert } from "assert";
import * as path from "path";
import { test } from "node:test";
import { itemsIn, loadModel, newItemYaml, nextId } from "../../core/model";
import { parse } from "yaml";

const ROOT = path.resolve(__dirname, "../../../../..");

test("loads the repository data model", () => {
  const m = loadModel(ROOT);
  assert.equal(m.errors.length, 0, m.errors.join("\n"));
  assert.ok(m.kas.length >= 16);
  assert.ok(m.items.has("SWE-3.2"));
  assert.equal(m.items.get("SWE-3.2")!.ka, "SWE");
  assert.ok(m.concepts.get("sim-to-real")!.line > 0);
  assert.ok(m.frameworks.get("ahep4")!.outcomes.some((o) => o.code === "C9"));
  assert.ok(m.profiles.length >= 1);
  assert.ok(m.programmes.length >= 1);
  assert.equal(m.institutions.get("example-university")!.fictional, true);
  const example = m.programmes.find((p) => p.institution === "example-university")!;
  assert.equal(example.institutionName, "Example University");
});

test("sorts items by major and minor number", () => {
  const ids = itemsIn(loadModel(ROOT), "SWE").map((i) => i.id);
  assert.deepEqual(ids, [...ids].sort((a, b) => Number(a.split(".")[0].split("-")[1]) - Number(b.split(".")[0].split("-")[1]) || Number(a.split(".")[1]) - Number(b.split(".")[1])));
});

test("suggests the next free id", () => {
  const m = loadModel(ROOT);
  assert.equal(nextId(m, "SWE", 3), "SWE-3.3");
  assert.equal(nextId(m, "CTRL"), "CTRL-1.1");
  assert.ok(!m.items.has(nextId(m, "SYS")));
});

test("new item template is valid YAML with the required fields", () => {
  const d = parse(newItemYaml("CTRL-1.1", "CTRL", "PID control", "0.1"));
  for (const k of ["id", "title", "ka", "tier", "status", "since", "outcome", "evidenced_by", "concepts"]) {
    assert.ok(k in d, k);
  }
  assert.equal(d.since, "0.1");
});
