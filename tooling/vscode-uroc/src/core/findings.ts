/**
 * Reading `uroc validate --format json` output and placing findings on lines.
 */
import { ID_IN_TEXT_RE } from "./model";

export interface Finding {
  level: "error" | "warning";
  path: string; // relative to the repository root
  message: string;
  line: number | null; // 1-based, when uroc knows it
}

export interface ValidationResult {
  items: number;
  knowledge_areas: number;
  findings: Finding[];
}

export function parseValidation(stdout: string): ValidationResult {
  const start = stdout.indexOf("{");
  if (start < 0) {
    throw new Error("uroc validate produced no JSON output");
  }
  return JSON.parse(stdout.slice(start)) as ValidationResult;
}

/**
 * 0-based line a finding most likely refers to. Uses the line uroc gives;
 * otherwise searches the file for the key named in a schema message, or for
 * an id or quoted token in the message; otherwise the first line.
 */
export function locateLine(lines: string[], f: Finding): number {
  if (f.line && f.line > 0) {
    return Math.min(f.line - 1, Math.max(lines.length - 1, 0));
  }
  const schema = f.message.match(/^schema: ([^:]+):/);
  if (schema && schema[1] !== "(root)") {
    const parts = schema[1].split("/").filter((p) => !/^\d+$/.test(p));
    const key = parts[parts.length - 1];
    const idx = lines.findIndex((l) => new RegExp(`^\\s*(-\\s*)?${escape(key)}\\s*:`).test(l));
    if (idx >= 0) return idx;
  }
  const tokens: string[] = [];
  for (const m of f.message.matchAll(ID_IN_TEXT_RE)) tokens.push(m[0]);
  for (const m of f.message.matchAll(/'([^']+)'|`([^`]+)`/g)) tokens.push(m[1] ?? m[2]);
  for (const t of tokens) {
    const idx = lines.findIndex((l) => l.includes(t));
    if (idx >= 0) return idx;
  }
  return 0;
}

function escape(s: string): string {
  return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}
