/**
 * Side bar browsers: Body of Knowledge (Knowledge Areas and items), job
 * profiles and programme mappings.
 */
import * as vscode from "vscode";
import { Item, UrocModel, itemsIn } from "./core/model";
import { ModelGetter } from "./providers";

const STATUS_ICON: Record<string, string> = {
  draft: "edit",
  review: "eye",
  stable: "pass",
  deprecated: "circle-slash",
};

export class Node extends vscode.TreeItem {
  constructor(
    label: string,
    collapsible: vscode.TreeItemCollapsibleState,
    public readonly children: () => Node[] = () => [],
  ) {
    super(label, collapsible);
  }
}

function openCommand(file: string): vscode.Command {
  return { command: "vscode.open", title: "Open", arguments: [vscode.Uri.file(file)] };
}

function itemNode(model: UrocModel, it: Item | undefined, id: string, extra?: string): Node {
  const n = new Node(id, vscode.TreeItemCollapsibleState.None);
  if (!it) {
    n.description = `unknown item${extra ? ` · ${extra}` : ""}`;
    n.iconPath = new vscode.ThemeIcon("warning");
    return n;
  }
  n.description = extra ? `${it.title} · ${extra}` : it.title;
  n.tooltip = new vscode.MarkdownString(`**${it.id}: ${it.title}**\n\n${it.tier} · ${it.status}\n\n${it.outcome ?? ""}`);
  n.iconPath = new vscode.ThemeIcon(STATUS_ICON[it.status ?? ""] ?? "circle-outline");
  n.command = openCommand(it.file);
  n.resourceUri = vscode.Uri.file(it.file);
  n.contextValue = "urocItem";
  return n;
}

abstract class BaseTree implements vscode.TreeDataProvider<Node> {
  private emitter = new vscode.EventEmitter<Node | undefined>();
  readonly onDidChangeTreeData = this.emitter.event;

  constructor(protected getModel: ModelGetter) {}

  refresh(): void {
    this.emitter.fire(undefined);
  }

  getTreeItem(n: Node): vscode.TreeItem {
    return n;
  }

  getChildren(n?: Node): Node[] {
    if (n) return n.children();
    const model = this.getModel();
    return model ? this.roots(model) : [];
  }

  protected abstract roots(model: UrocModel): Node[];
}

export class ItemsTree extends BaseTree {
  protected roots(model: UrocModel): Node[] {
    return model.kas.map((ka) => {
      const items = itemsIn(model, ka.code);
      const n = new Node(
        `${ka.code}: ${ka.name}`,
        items.length ? vscode.TreeItemCollapsibleState.Collapsed : vscode.TreeItemCollapsibleState.None,
        () => items.map((it) => itemNode(model, it, it.id)),
      );
      n.description = `${items.length} item${items.length === 1 ? "" : "s"}`;
      n.tooltip = ka.summary;
      n.iconPath = new vscode.ThemeIcon(ka.group === "industry-gap" ? "star-full" : ka.group === "cross-cutting" ? "symbol-misc" : "folder");
      n.contextValue = "urocKa";
      return n;
    });
  }
}

export class ProfilesTree extends BaseTree {
  protected roots(model: UrocModel): Node[] {
    return model.profiles.map((p) => {
      const needs = Object.entries(p.needs);
      const n = new Node(p.title, vscode.TreeItemCollapsibleState.Collapsed, () =>
        needs.map(([id, depth]) => itemNode(model, model.items.get(id), id, depth)),
      );
      n.description = `${p.level ?? ""}${p.fictional ? " · example" : ""} · ${needs.length} items`;
      n.iconPath = new vscode.ThemeIcon("person");
      n.command = openCommand(p.file);
      return n;
    });
  }
}

export class ProgrammesTree extends BaseTree {
  protected roots(model: UrocModel): Node[] {
    return model.programmes.map((p) => {
      const n = new Node(p.programme, vscode.TreeItemCollapsibleState.Collapsed, () =>
        p.modules.map((m) => {
          const covers = Object.entries(m.covers);
          const mn = new Node(`${m.code}`, vscode.TreeItemCollapsibleState.Collapsed, () =>
            covers.map(([id, level]) => itemNode(model, model.items.get(id), id, level)),
          );
          mn.description = `${m.title} · ${covers.length} items`;
          mn.iconPath = new vscode.ThemeIcon("book");
          return mn;
        }),
      );
      n.description = `${p.institutionName}${p.fictional ? " · example" : ""}`;
      n.iconPath = new vscode.ThemeIcon("mortar-board");
      n.command = openCommand(p.file);
      return n;
    });
  }
}
