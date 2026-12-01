/**
 * Completion, hover and go-to-definition against the URoC data model.
 */
import * as path from "path";
import * as vscode from "vscode";
import { completionContext, enumValues, fileKind, tokenAt, crosswalkFramework } from "./core/context";
import { ID_RE, UrocModel, compareIds } from "./core/model";

export type ModelGetter = () => UrocModel | undefined;

export const SELECTOR: vscode.DocumentSelector = [
  { scheme: "file", language: "yaml" },
  { scheme: "file", pattern: "**/mappings/crosswalks/*.csv" },
];

function relPath(model: UrocModel, doc: vscode.TextDocument): string {
  return path.relative(model.root, doc.uri.fsPath).replace(/\\/g, "/");
}

function lines(doc: vscode.TextDocument): string[] {
  return doc.getText().split(/\r?\n/);
}

function itemDoc(model: UrocModel, id: string): vscode.MarkdownString | undefined {
  const it = model.items.get(id);
  if (!it) return undefined;
  const ka = model.kas.find((k) => k.code === it.ka);
  const md = new vscode.MarkdownString();
  md.appendMarkdown(`**${it.id}: ${it.title}**\n\n`);
  md.appendMarkdown(`${ka ? ka.name : it.ka} · ${it.tier ?? "?"} · ${it.status ?? "?"}\n\n`);
  if (it.outcome) md.appendMarkdown(`${it.outcome}\n\n`);
  if (it.requires.length) md.appendMarkdown(`Requires: ${it.requires.join(", ")}\n\n`);
  if (it.concepts.length) md.appendMarkdown(`Concepts: ${it.concepts.join(", ")}`);
  return md;
}

export class UrocCompletionProvider implements vscode.CompletionItemProvider {
  constructor(private getModel: ModelGetter) {}

  provideCompletionItems(doc: vscode.TextDocument, pos: vscode.Position): vscode.CompletionItem[] | undefined {
    const model = this.getModel();
    if (!model) return undefined;
    const rel = relPath(model, doc);
    const kind = fileKind(rel);
    if (!kind) return undefined;
    const ctx = completionContext(kind, rel, lines(doc), pos.line, pos.character);
    if (!ctx) return undefined;
    const range = doc.getWordRangeAtPosition(pos, /[A-Za-z0-9_.-]+/);

    const make = (label: string, detail: string, k: vscode.CompletionItemKind, docs?: vscode.MarkdownString | string, sort?: string) => {
      const ci = new vscode.CompletionItem({ label, description: detail }, k);
      ci.detail = detail;
      ci.documentation = docs;
      ci.range = range;
      ci.sortText = sort ?? label;
      return ci;
    };

    switch (ctx.kind) {
      case "itemId": {
        const self = kind === "item" ? doc.getText().match(/^id:\s*(\S+)/m)?.[1] : undefined;
        return [...model.items.values()]
          .filter((i) => i.id !== self)
          .sort((a, b) => compareIds(a.id, b.id))
          .map((i, n) =>
            make(i.id, i.title, vscode.CompletionItemKind.Reference, itemDoc(model, i.id), String(n).padStart(4, "0")),
          );
      }
      case "concept":
        return [...model.concepts.values()].map((c) =>
          make(c.id, c.name, vscode.CompletionItemKind.EnumMember, c.definition),
        );
      case "ka":
        return model.kas.map((k) => make(k.code, k.name, vscode.CompletionItemKind.Module, k.summary));
      case "framework":
        return [...model.frameworks.values()].map((f) => make(f.id, f.shortName, vscode.CompletionItemKind.Module, f.name));
      case "outcome": {
        const fw = ctx.framework ? model.frameworks.get(ctx.framework) : undefined;
        return (fw?.outcomes ?? []).map((o, n) =>
          make(o.code, o.title, vscode.CompletionItemKind.EnumMember, `${fw!.shortName} ${o.code}: ${o.title}`, String(n).padStart(4, "0")),
        );
      }
      default:
        return enumValues(ctx.kind).map((v, n) => make(v, ctx.kind, vscode.CompletionItemKind.Value, undefined, String(n)));
    }
  }
}

export class UrocHoverProvider implements vscode.HoverProvider {
  constructor(private getModel: ModelGetter) {}

  provideHover(doc: vscode.TextDocument, pos: vscode.Position): vscode.Hover | undefined {
    const model = this.getModel();
    if (!model) return undefined;
    const t = tokenAt(doc.lineAt(pos.line).text, pos.character);
    if (!t) return undefined;
    const range = new vscode.Range(pos.line, t.start, pos.line, t.end);
    if (ID_RE.test(t.token)) {
      const md = itemDoc(model, t.token);
      return new vscode.Hover(md ?? new vscode.MarkdownString(`$(warning) Unknown item **${t.token}**`), range);
    }
    const concept = model.concepts.get(t.token);
    if (concept) {
      return new vscode.Hover(new vscode.MarkdownString(`**Concept: ${concept.name}**\n\n${concept.definition ?? ""}`), range);
    }
    const rel = relPath(model, doc);
    if (fileKind(rel) === "crosswalk") {
      const fw = model.frameworks.get(crosswalkFramework(rel) ?? "");
      const o = fw?.outcomes.find((x) => x.code === t.token);
      if (o) return new vscode.Hover(new vscode.MarkdownString(`**${fw!.shortName} ${o.code}**: ${o.title}`), range);
    }
    return undefined;
  }
}

export class UrocDefinitionProvider implements vscode.DefinitionProvider {
  constructor(private getModel: ModelGetter) {}

  provideDefinition(doc: vscode.TextDocument, pos: vscode.Position): vscode.Location | undefined {
    const model = this.getModel();
    if (!model) return undefined;
    const t = tokenAt(doc.lineAt(pos.line).text, pos.character);
    if (!t) return undefined;
    const item = model.items.get(t.token);
    if (item) return new vscode.Location(vscode.Uri.file(item.file), new vscode.Position(0, 0));
    const concept = model.concepts.get(t.token);
    if (concept) {
      return new vscode.Location(vscode.Uri.file(path.join(model.root, "bok", "concepts.yaml")), new vscode.Position(concept.line, 0));
    }
    return undefined;
  }
}
