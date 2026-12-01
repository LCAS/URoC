/**
 * Works out what kind of value belongs at a cursor position in a URoC file,
 * so completion, hover and definition can offer the right part of the data
 * model. Pure functions over text lines; no VS Code imports.
 */

export type FileKind = "item" | "concepts" | "programme" | "profile" | "labs" | "crosswalk" | "knowledge-areas";

export type ValueKind =
  | "itemId"
  | "concept"
  | "ka"
  | "tier"
  | "status"
  | "coverage"
  | "depth"
  | "outcome"
  | "strength"
  | "framework";

export interface CompletionContext {
  kind: ValueKind;
  /** Framework id, for outcome codes in a crosswalk. */
  framework?: string;
}

const ENUMS: Record<string, string[]> = {
  tier: ["core", "extended"],
  status: ["draft", "review", "stable", "deprecated"],
  coverage: ["taught", "assessed"],
  depth: ["aware", "apply", "lead"],
  strength: ["primary", "supporting"],
};

export function enumValues(kind: ValueKind): string[] {
  return ENUMS[kind] ?? [];
}

/** Classify a file by its path relative to the repository root (forward slashes). */
export function fileKind(rel: string): FileKind | undefined {
  const p = rel.replace(/\\/g, "/");
  if (/^bok\/[A-Z]{2,4}\/items\/[^/]+\.yaml$/.test(p)) return "item";
  if (p === "bok/concepts.yaml") return "concepts";
  if (p === "bok/knowledge-areas.yaml") return "knowledge-areas";
  if (/^mappings\/programmes\/[^/]+\.yaml$/.test(p)) return "programme";
  if (/^profiles\/[^/]+\.yaml$/.test(p)) return "profile";
  if (p === "labs/registry.yaml") return "labs";
  if (/^mappings\/crosswalks\/bok-[^/]+\.csv$/.test(p)) return "crosswalk";
  return undefined;
}

/** Framework id of a crosswalk file: mappings/crosswalks/bok-ahep4.csv -> ahep4. */
export function crosswalkFramework(rel: string): string | undefined {
  const m = rel.replace(/\\/g, "/").match(/bok-([^/]+)\.csv$/);
  return m?.[1];
}

const KEY_KINDS: Partial<Record<FileKind, Record<string, ValueKind>>> = {
  item: { requires: "itemId", related: "itemId", replaced_by: "itemId", concepts: "concept", ka: "ka", tier: "tier", status: "status" },
  concepts: { broader: "concept" },
  labs: { covers: "itemId" },
  programme: { accreditation_frameworks: "framework" },
  profile: {},
};

/** Keys whose children are "item id: value" mappings. */
const MAP_PARENTS: Partial<Record<FileKind, Record<string, ValueKind>>> = {
  programme: { covers: "coverage" },
  profile: { needs: "depth" },
};

function indent(line: string): number {
  return line.length - line.trimStart().length;
}

function isBlankOrComment(line: string): boolean {
  const t = line.trim();
  return t === "" || t.startsWith("#");
}

/** Nearest enclosing "key:" line above `line` with indent <= `maxIndent` (or < when strict). */
function parentKey(lines: string[], line: number, maxIndent: number, strict: boolean): string | undefined {
  for (let i = line - 1; i >= 0; i--) {
    const l = lines[i];
    if (isBlankOrComment(l)) continue;
    const ind = indent(l);
    const tooDeep = strict ? ind >= maxIndent : ind > maxIndent;
    if (tooDeep) continue;
    const m = l.match(/^\s*(?:-\s*)?([A-Za-z_][\w]*)\s*:\s*(#.*)?$/);
    if (m) return m[1];
    if (/^\s*-/.test(l) && ind === maxIndent) continue; // sibling list entry
    return undefined;
  }
  return undefined;
}

export function completionContext(kind: FileKind, rel: string, lines: string[], line: number, character: number): CompletionContext | undefined {
  const text = lines[line] ?? "";
  const before = text.slice(0, character);

  if (kind === "crosswalk") {
    if (line === 0) return undefined; // header
    const col = (before.match(/,/g) ?? []).length;
    if (col === 0) return { kind: "itemId" };
    if (col === 1) return { kind: "outcome", framework: crosswalkFramework(rel) };
    if (col === 2) return { kind: "strength" };
    return undefined;
  }

  const keyKinds = KEY_KINDS[kind] ?? {};
  const mapParents = MAP_PARENTS[kind] ?? {};

  // "SWE-1.1: assess|" inside covers or needs
  const valueOfIdKey = before.match(/^(\s*)[A-Z]{2,4}-\d+\.\d+\s*:\s*[a-z]*$/);
  if (valueOfIdKey) {
    const p = parentKey(lines, line, indent(text), true);
    if (p && mapParents[p]) return { kind: mapParents[p] };
    return undefined;
  }

  // "    SWE-|" as a key inside covers or needs
  if (/^\s+[A-Z0-9.-]*$/.test(before) && !before.trimStart().startsWith("-")) {
    const p = parentKey(lines, line, indent(text), true);
    if (p && mapParents[p]) return { kind: "itemId" };
  }

  // "key: value|" or "key: [a, b|" on the same line
  const inline = before.match(/^\s*(?:-\s*)?([A-Za-z_][\w]*)\s*:\s*(.*)$/);
  if (inline) {
    const k = keyKinds[inline[1]];
    return k ? { kind: k } : undefined;
  }

  // "  - value|" in a block list
  if (/^\s*-\s*[\w.-]*$/.test(before)) {
    const p = parentKey(lines, line, indent(text), false);
    if (p && keyKinds[p]) return { kind: keyKinds[p] };
  }
  return undefined;
}

/** The token under the cursor, if it is an item id, a concept id or an outcome code. */
export function tokenAt(text: string, character: number): { token: string; start: number; end: number } | undefined {
  const re = /[A-Za-z0-9_.-]+/g;
  let m: RegExpExecArray | null;
  while ((m = re.exec(text))) {
    const start = m.index;
    const end = start + m[0].length;
    if (character >= start && character <= end) {
      return { token: m[0].replace(/[.]+$/, ""), start, end };
    }
  }
  return undefined;
}
