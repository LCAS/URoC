/**
 * URoC extension entry point: wires the data model, editor support, side bar,
 * commands and validation together.
 */
import * as fs from "fs";
import * as path from "path";
import * as vscode from "vscode";
import { fileKind } from "./core/context";
import { UrocModel, isUrocRoot, loadModel, newItemYaml, nextId } from "./core/model";
import { SELECTOR, UrocCompletionProvider, UrocDefinitionProvider, UrocHoverProvider } from "./providers";
import { MAKE_TARGETS, UrocTaskProvider, Validator, generate, makeTask } from "./runner";
import { ItemsTree, ProfilesTree, ProgrammesTree } from "./tree";

let model: UrocModel | undefined;

export function getModel(): UrocModel | undefined {
  return model;
}

export async function activate(context: vscode.ExtensionContext) {
  const folder = vscode.workspace.workspaceFolders?.find((f) => isUrocRoot(f.uri.fsPath));
  if (!folder) return;
  const root = folder.uri.fsPath;

  const trees = [new ItemsTree(getModel), new ProfilesTree(getModel), new ProgrammesTree(getModel)];
  const reload = () => {
    model = loadModel(root);
    trees.forEach((t) => t.refresh());
  };
  reload();

  context.subscriptions.push(
    vscode.window.registerTreeDataProvider("uroc.items", trees[0]),
    vscode.window.registerTreeDataProvider("uroc.profiles", trees[1]),
    vscode.window.registerTreeDataProvider("uroc.programmes", trees[2]),
    vscode.languages.registerCompletionItemProvider(SELECTOR, new UrocCompletionProvider(getModel), "-", " ", ",", "[", ":"),
    vscode.languages.registerHoverProvider(SELECTOR, new UrocHoverProvider(getModel)),
    vscode.languages.registerDefinitionProvider(SELECTOR, new UrocDefinitionProvider(getModel)),
    vscode.tasks.registerTaskProvider("uroc", new UrocTaskProvider(folder)),
  );

  const validator = new Validator(root);
  context.subscriptions.push(validator);

  // Reload the model when data files change on disk (including git checkouts)
  const watcher = vscode.workspace.createFileSystemWatcher(
    new vscode.RelativePattern(folder, "{bok,mappings,profiles,labs}/**/*.{yaml,csv}"),
  );
  let timer: NodeJS.Timeout | undefined;
  const debounced = () => {
    if (timer) clearTimeout(timer);
    timer = setTimeout(reload, 300);
  };
  watcher.onDidChange(debounced);
  watcher.onDidCreate(debounced);
  watcher.onDidDelete(debounced);
  context.subscriptions.push(watcher);

  context.subscriptions.push(
    vscode.workspace.onDidSaveTextDocument(async (doc) => {
      const rel = path.relative(root, doc.uri.fsPath).replace(/\\/g, "/");
      if (!fileKind(rel) && !rel.startsWith("bok/") && !rel.startsWith("mappings/")) return;
      reload();
      const cfg = vscode.workspace.getConfiguration("uroc");
      if (cfg.get<boolean>("generateOnSave")) await generate(root);
      if (cfg.get<boolean>("validateOnSave")) await validator.run();
    }),
  );

  const run = (target: string) => () => vscode.tasks.executeTask(makeTask(folder, target));
  context.subscriptions.push(
    vscode.commands.registerCommand("uroc.validate", async () => {
      const r = await validator.run();
      if (r) {
        const errors = r.findings.filter((f) => f.level === "error").length;
        vscode.window.setStatusBarMessage(`URoC: ${errors} error(s), ${r.findings.length - errors} warning(s)`, 5000);
      }
    }),
    vscode.commands.registerCommand("uroc.generate", async () => {
      const ok = await generate(root);
      vscode.window.setStatusBarMessage(ok ? "URoC: generated content updated" : "URoC: generate failed, see make generate", 5000);
      await validator.run();
    }),
    vscode.commands.registerCommand("uroc.check", run("check")),
    vscode.commands.registerCommand("uroc.programmeReports", run("programme-reports")),
    vscode.commands.registerCommand("uroc.profileReports", run("profile-reports")),
    vscode.commands.registerCommand("uroc.report", run("report")),
    vscode.commands.registerCommand("uroc.site", run("site")),
    vscode.commands.registerCommand("uroc.setup", run("setup")),
    vscode.commands.registerCommand("uroc.refresh", reload),
    vscode.commands.registerCommand("uroc.newItem", (node?: { contextValue?: string; label?: string }) => newItem(root, node)),
  );

  // Initial validation, so problems show as soon as the workspace opens
  if (vscode.workspace.getConfiguration("uroc").get<boolean>("validateOnSave")) validator.run();

  return { getModel, targets: Object.keys(MAKE_TARGETS) };
}

async function newItem(root: string, node?: { contextValue?: string; label?: string }) {
  if (!model) return;
  const preset = node?.contextValue === "urocKa" ? String(node.label).split(":")[0] : undefined;
  const ka =
    preset ??
    (
      await vscode.window.showQuickPick(
        model.kas.map((k) => ({ label: k.code, description: k.name })),
        { placeHolder: "Knowledge Area for the new item" },
      )
    )?.label;
  if (!ka) return;
  const suggested = nextId(model, ka);
  const id = await vscode.window.showInputBox({
    prompt: "Item id (the next free id is suggested; ids are permanent)",
    value: suggested,
    validateInput: (v) =>
      !new RegExp(`^${ka}-\\d+\\.\\d+$`).test(v) ? `Use the form ${ka}-<major>.<minor>` : model?.items.has(v) ? `${v} already exists` : undefined,
  });
  if (!id) return;
  const title = await vscode.window.showInputBox({ prompt: "Short title, sentence case", validateInput: (v) => (v.length < 3 ? "Too short" : undefined) });
  if (!title) return;
  const since = (model.version.match(/^(\d+\.\d+)/)?.[1]) ?? "0.1";
  const file = path.join(root, "bok", ka, "items", `${id}.yaml`);
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, newItemYaml(id, ka, title, since), { flag: "wx" });
  const doc = await vscode.workspace.openTextDocument(file);
  await vscode.window.showTextDocument(doc);
}

export function deactivate() {}
