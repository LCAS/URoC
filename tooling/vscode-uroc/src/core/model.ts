/**
 * In-memory index of the URoC data model, built from the repository files.
 * Pure Node: no VS Code imports, so it can be unit-tested.
 */
import * as fs from "fs";
import * as path from "path";
import { parse } from "yaml";

export const ID_RE = /^[A-Z]{2,4}-\d+\.\d+$/;
export const ID_IN_TEXT_RE = /\b[A-Z]{2,4}-\d+\.\d+\b/g;

export interface Item {
  id: string;
  title: string;
  ka: string;
  tier?: string;
  status?: string;
  outcome?: string;
  concepts: string[];
  requires: string[];
  file: string; // absolute path
}

export interface KnowledgeArea {
  code: string;
  name: string;
  group?: string;
  tier?: string;
  summary?: string;
}

export interface Concept {
  id: string;
  name: string;
  definition?: string;
  line: number; // 0-based line of "- id:" in concepts.yaml
}

export interface Outcome {
  code: string;
  title: string;
}

export interface Framework {
  id: string;
  name: string;
  shortName: string;
  outcomes: Outcome[];
  file: string;
}

export interface Profile {
  id: string;
  title: string;
  level?: string;
  fictional?: boolean;
  needs: Record<string, string>;
  file: string;
}

export interface Module {
  code: string;
  title: string;
  covers: Record<string, string>;
}

export interface Institution {
  id: string;
  name: string;
  url?: string;
  fictional?: boolean;
}

export interface Programme {
  programme: string;
  /** Institution id from mappings/institutions.yaml. */
  institution: string;
  /** Display name of the institution, or the id if it is not registered. */
  institutionName: string;
  url?: string;
  fictional?: boolean;
  modules: Module[];
  file: string;
}

export interface UrocModel {
  root: string;
  version: string;
  kas: KnowledgeArea[];
  items: Map<string, Item>;
  concepts: Map<string, Concept>;
  frameworks: Map<string, Framework>;
  profiles: Profile[];
  institutions: Map<string, Institution>;
  programmes: Programme[];
  errors: string[];
}

function readYaml(file: string, errors: string[]): any {
  try {
    return parse(fs.readFileSync(file, "utf8"));
  } catch (e: any) {
    errors.push(`${file}: ${e.message ?? e}`);
    return undefined;
  }
}

function list(dir: string, ext: string): string[] {
  if (!fs.existsSync(dir)) {
    return [];
  }
  return fs
    .readdirSync(dir)
    .filter((f) => f.endsWith(ext) && !f.startsWith("_"))
    .sort()
    .map((f) => path.join(dir, f));
}

export function isUrocRoot(root: string): boolean {
  return fs.existsSync(path.join(root, "bok", "knowledge-areas.yaml"));
}

export function loadModel(root: string): UrocModel {
  const errors: string[] = [];
  const model: UrocModel = {
    root,
    version: "",
    kas: [],
    items: new Map(),
    concepts: new Map(),
    frameworks: new Map(),
    profiles: [],
    institutions: new Map(),
    programmes: [],
    errors,
  };
  const versionFile = path.join(root, "VERSION");
  if (fs.existsSync(versionFile)) {
    model.version = fs.readFileSync(versionFile, "utf8").trim();
  }

  const kaData = readYaml(path.join(root, "bok", "knowledge-areas.yaml"), errors);
  for (const ka of kaData?.knowledge_areas ?? []) {
    if (ka?.code) {
      model.kas.push({ code: ka.code, name: ka.name ?? ka.code, group: ka.group, tier: ka.tier, summary: ka.summary });
    }
  }

  const conceptFile = path.join(root, "bok", "concepts.yaml");
  if (fs.existsSync(conceptFile)) {
    const lines = fs.readFileSync(conceptFile, "utf8").split(/\r?\n/);
    const data = readYaml(conceptFile, errors);
    for (const c of data?.concepts ?? []) {
      if (!c?.id) {
        continue;
      }
      const line = lines.findIndex((l) => new RegExp(`^\\s*-\\s*id:\\s*${c.id}\\s*$`).test(l));
      model.concepts.set(c.id, { id: c.id, name: c.name ?? c.id, definition: c.definition, line: Math.max(line, 0) });
    }
  }

  for (const ka of model.kas) {
    for (const file of list(path.join(root, "bok", ka.code, "items"), ".yaml")) {
      const d = readYaml(file, errors);
      if (!d?.id) {
        continue;
      }
      model.items.set(d.id, {
        id: d.id,
        title: d.title ?? "",
        ka: d.ka ?? ka.code,
        tier: d.tier,
        status: d.status,
        outcome: typeof d.outcome === "string" ? d.outcome.trim() : undefined,
        concepts: d.concepts ?? [],
        requires: d.requires ?? [],
        file,
      });
    }
  }

  for (const file of list(path.join(root, "mappings", "frameworks"), ".yaml")) {
    const d = readYaml(file, errors);
    if (d?.id) {
      model.frameworks.set(d.id, {
        id: d.id,
        name: d.name ?? d.id,
        shortName: d.short_name ?? d.id,
        outcomes: (d.outcomes ?? []).map((o: any) => ({ code: String(o.code), title: o.title ?? "" })),
        file,
      });
    }
  }

  for (const file of list(path.join(root, "profiles"), ".yaml")) {
    const d = readYaml(file, errors);
    if (d?.id) {
      model.profiles.push({ id: d.id, title: d.title ?? d.id, level: d.level, fictional: d.fictional, needs: d.needs ?? {}, file });
    }
  }

  const instFile = path.join(root, "mappings", "institutions.yaml");
  if (fs.existsSync(instFile)) {
    for (const i of readYaml(instFile, errors)?.institutions ?? []) {
      if (i?.id) {
        model.institutions.set(i.id, { id: i.id, name: i.name ?? i.id, url: i.url, fictional: i.fictional });
      }
    }
  }

  for (const file of list(path.join(root, "mappings", "programmes"), ".yaml")) {
    const d = readYaml(file, errors);
    if (d?.programme) {
      model.programmes.push({
        programme: d.programme,
        institution: d.institution ?? "",
        institutionName: model.institutions.get(d.institution)?.name ?? d.institution ?? "",
        url: d.url,
        fictional: d.fictional,
        modules: (d.modules ?? []).map((m: any) => ({ code: m.code, title: m.title ?? "", covers: m.covers ?? {} })),
        file,
      });
    }
  }
  return model;
}

/** Items of one Knowledge Area, sorted by major then minor number. */
export function itemsIn(model: UrocModel, ka: string): Item[] {
  return [...model.items.values()].filter((i) => i.ka === ka).sort((a, b) => compareIds(a.id, b.id));
}

export function compareIds(a: string, b: string): number {
  const pa = a.split(/[-.]/);
  const pb = b.split(/[-.]/);
  if (pa[0] !== pb[0]) {
    return pa[0] < pb[0] ? -1 : 1;
  }
  return Number(pa[1]) - Number(pb[1]) || Number(pa[2]) - Number(pb[2]);
}

/** Next free id in a Knowledge Area: same major group as given, or the highest one. */
export function nextId(model: UrocModel, ka: string, major?: number): string {
  const ids = itemsIn(model, ka).map((i) => i.id.split(/[-.]/).map((x, n) => (n === 0 ? 0 : Number(x))));
  const majors = ids.map((p) => p[1]);
  const m = major ?? (majors.length ? Math.max(...majors) : 1);
  const minors = ids.filter((p) => p[1] === m).map((p) => p[2]);
  const minor = minors.length ? Math.max(...minors) + 1 : 1;
  return `${ka}-${m}.${minor}`;
}

/** YAML for a new draft item, following schema/item.schema.json. */
export function newItemYaml(id: string, ka: string, title: string, since: string): string {
  return [
    "# yaml-language-server: $schema=../../../schema/item.schema.json",
    `id: ${id}`,
    `title: ${title}`,
    `ka: ${ka}`,
    "tier: core",
    "status: draft",
    `since: "${since}"`,
    "outcome: >",
    "  The graduate can ...",
    "evidenced_by: ...",
    "concepts: []",
    "requires: []",
    "example_assessment: ...",
    "",
  ].join("\n");
}
