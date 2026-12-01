import { strict as assert } from "assert";
import { test } from "node:test";
import { completionContext, crosswalkFramework, fileKind, tokenAt } from "../../core/context";

const at = (kind: any, rel: string, text: string) => {
  const lines = text.split("\n");
  const line = lines.findIndex((l) => l.includes("|"));
  const ch = lines[line].indexOf("|");
  lines[line] = lines[line].replace("|", "");
  return completionContext(kind, rel, lines, line, ch)?.kind;
};

test("classifies files", () => {
  assert.equal(fileKind("bok/SWE/items/SWE-3.2.yaml"), "item");
  assert.equal(fileKind("mappings/crosswalks/bok-ahep4.csv"), "crosswalk");
  assert.equal(fileKind("profiles/profile-x.yaml"), "profile");
  assert.equal(fileKind("docs/index.md"), undefined);
  assert.equal(crosswalkFramework("mappings/crosswalks/bok-ahep4.csv"), "ahep4");
});

test("item files: ids, concepts, enums", () => {
  const rel = "bok/SWE/items/SWE-4.1.yaml";
  assert.equal(at("item", rel, "id: SWE-4.1\nrequires: [SWE-3.2, |]"), "itemId");
  assert.equal(at("item", rel, "requires:\n  - SWE-3.2\n  - SW|"), "itemId");
  assert.equal(at("item", rel, "concepts: [test|"), "concept");
  assert.equal(at("item", rel, "concepts:\n- testing\n- |"), "concept");
  assert.equal(at("item", rel, "tier: |"), "tier");
  assert.equal(at("item", rel, "status: dr|"), "status");
  assert.equal(at("item", rel, "ka: |"), "ka");
  assert.equal(at("item", rel, "title: |"), undefined);
});

test("programme covers: item keys and coverage values", () => {
  const rel = "mappings/programmes/x.yaml";
  const base = "modules:\n  - code: A\n    covers:\n      SWE-1.1: assessed\n";
  assert.equal(at("programme", rel, base + "      SW|"), "itemId");
  assert.equal(at("programme", rel, base + "      SWE-2.1: |"), "coverage");
  assert.equal(at("programme", rel, "accreditation_frameworks: [|"), "framework");
});

test("profile needs: item keys and depth values", () => {
  const rel = "profiles/p.yaml";
  assert.equal(at("profile", rel, "needs:\n  SYS-1.1: aware\n  |"), "itemId");
  assert.equal(at("profile", rel, "needs:\n  SYS-1.1: ap|"), "depth");
});

test("labs and concepts", () => {
  assert.equal(at("labs", "labs/registry.yaml", "labs:\n  - id: lab-x\n    covers: [SIM-2.3, |]"), "itemId");
  assert.equal(at("concepts", "bok/concepts.yaml", "  - id: x\n    broader: [|]"), "concept");
});

test("crosswalk columns", () => {
  const rel = "mappings/crosswalks/bok-ahep4.csv";
  const head = "bok_id,outcome,strength,rationale\n";
  assert.equal(at("crosswalk", rel, head + "SW|"), "itemId");
  assert.equal(completionContext("crosswalk", rel, (head + "SWE-1.1,C").split("\n"), 1, 9)?.framework, "ahep4");
  assert.equal(at("crosswalk", rel, head + "SWE-1.1,C16,|"), "strength");
  assert.equal(at("crosswalk", rel, "bok_|id,outcome"), undefined);
});

test("token under the cursor", () => {
  assert.equal(tokenAt("requires: [SWE-3.2, SYS-2.1]", 13)?.token, "SWE-3.2");
  assert.equal(tokenAt("concepts: [sim-to-real]", 15)?.token, "sim-to-real");
});
