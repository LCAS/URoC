import { strict as assert } from "assert";
import { test } from "node:test";
import { locateLine, parseValidation } from "../../core/findings";

const lines = ["id: SWE-3.2", "tier: essential", "requires: [SWE-9.9]", "concepts: [teleportation]"];

test("uses the line uroc gives", () => {
  assert.equal(locateLine(lines, { level: "error", path: "x", message: "m", line: 3 }), 2);
});

test("schema messages point at the key", () => {
  assert.equal(locateLine(lines, { level: "error", path: "x", message: "schema: tier: 'essential' is not one of", line: null }), 1);
});

test("unknown ids and quoted tokens are found in the file", () => {
  assert.equal(locateLine(lines, { level: "error", path: "x", message: "requires: unknown item SWE-9.9", line: null }), 2);
  assert.equal(locateLine(lines, { level: "error", path: "x", message: "unknown concept 'teleportation'", line: null }), 3);
});

test("parses uroc JSON even after other output", () => {
  const r = parseValidation('noise\n{"items": 2, "knowledge_areas": 1, "findings": []}');
  assert.equal(r.items, 2);
});
