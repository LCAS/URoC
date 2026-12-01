/** Integration tests: run inside VS Code with the repository open. */
import { strict as assert } from "assert";
import * as path from "path";
import * as vscode from "vscode";

export async function run(): Promise<void> {
  const failures: string[] = [];
  const check = async (name: string, fn: () => Promise<void>) => {
    try {
      await fn();
      console.log(`  ok  ${name}`);
    } catch (e: any) {
      failures.push(`${name}: ${e?.message ?? e}`);
      console.log(`  FAIL ${name}: ${e?.message ?? e}`);
    }
  };
  const root = vscode.workspace.workspaceFolders![0].uri.fsPath;
  const ext = vscode.extensions.all.find((e) => e.packageJSON.name === "uroc")!;
  const api: any = await ext.activate();

  await check("registers its commands", async () => {
    const cmds = await vscode.commands.getCommands(true);
    for (const c of ["uroc.validate", "uroc.generate", "uroc.check", "uroc.report", "uroc.newItem"]) {
      assert.ok(cmds.includes(c), c);
    }
  });

  await check("loads the data model", async () => {
    const model = api?.getModel?.();
    assert.ok(model && model.items.size >= 16);
  });

  await check("completes item ids in requires", async () => {
    const doc = await vscode.workspace.openTextDocument(path.join(root, "bok", "SWE", "items", "SWE-4.1.yaml"));
    const line = doc.getText().split(/\r?\n/).findIndex((l) => l.startsWith("requires:"));
    const pos = new vscode.Position(line, "requires: [".length);
    const list = await vscode.commands.executeCommand<vscode.CompletionList>("vscode.executeCompletionItemProvider", doc.uri, pos);
    const labels = list.items.map((i) => (typeof i.label === "string" ? i.label : i.label.label));
    assert.ok(labels.includes("SYS-1.1"), "SYS-1.1 offered");
    assert.ok(!labels.includes("SWE-4.1"), "item itself not offered");
  });

  await check("hover shows an item's outcome", async () => {
    const doc = await vscode.workspace.openTextDocument(path.join(root, "bok", "SWE", "items", "SWE-4.1.yaml"));
    const lines = doc.getText().split(/\r?\n/);
    const line = lines.findIndex((l) => l.startsWith("requires:"));
    const ch = lines[line].indexOf("SWE-3.2") + 2;
    const hovers = await vscode.commands.executeCommand<vscode.Hover[]>("vscode.executeHoverProvider", doc.uri, new vscode.Position(line, ch));
    const text = hovers.flatMap((h) => h.contents.map((c: any) => c.value ?? String(c))).join("\n");
    assert.ok(text.includes("Testing robot software"), text);
  });

  await check("go to definition opens the item file", async () => {
    const doc = await vscode.workspace.openTextDocument(path.join(root, "mappings", "crosswalks", "bok-ahep4.csv"));
    const locs = await vscode.commands.executeCommand<vscode.Location[]>("vscode.executeDefinitionProvider", doc.uri, new vscode.Position(1, 2));
    assert.ok(locs.length && locs[0].uri.fsPath.endsWith(path.join("items", "SYS-1.1.yaml")), JSON.stringify(locs));
  });

  const waitFor = async <T>(fn: () => T | undefined, ms = 30000): Promise<T> => {
    const end = Date.now() + ms;
    while (Date.now() < end) {
      const v = fn();
      if (v) return v;
      await new Promise((r) => setTimeout(r, 250));
    }
    throw new Error("timed out");
  };

  // A temporary, deliberately broken item (removed afterwards)
  const tmp = vscode.Uri.file(path.join(root, "bok", "CTRL", "items", "CTRL-9.9.yaml"));
  await vscode.workspace.fs.writeFile(
    tmp,
    Buffer.from(
      "# yaml-language-server: $schema=../../../schema/item.schema.json\n" +
        "id: CTRL-9.9\ntitle: Broken on purpose\nka: CTRL\ntier: essential\nstatus: draft\nsince: \"0.1\"\n" +
        "outcome: The graduate can do something useful with controllers.\nevidenced_by: A report.\n" +
        "concepts: [testing]\nrequires: [CTRL-8.8]\n",
    ),
  );
  try {
    await check("schema validation while typing (YAML extension)", async () => {
      const doc = await vscode.workspace.openTextDocument(tmp);
      await vscode.window.showTextDocument(doc);
      const diags = await waitFor(() => {
        const d = vscode.languages.getDiagnostics(tmp).filter((x) => x.source !== "uroc" && x.range.start.line === 4);
        return d.length ? d : undefined;
      });
      assert.ok(diags.length > 0, "a schema diagnostic on the tier line");
      console.log(`      schema diagnostic: ${diags[0].message.split("\n")[0]}`);
    });

    await check("uroc validate findings in the Problems panel", async () => {
      await vscode.commands.executeCommand("uroc.validate");
      const diags = await waitFor(() => {
        const d = vscode.languages.getDiagnostics(tmp).filter((x) => x.source === "uroc");
        return d.length ? d : undefined;
      }, 60000);
      const unknown = diags.find((d) => d.message.includes("CTRL-8.8"));
      assert.ok(unknown, diags.map((d) => d.message).join(" | "));
      assert.equal(unknown!.range.start.line, 10);
    });
  } finally {
    await vscode.commands.executeCommand("workbench.action.closeAllEditors");
    await vscode.workspace.fs.delete(tmp);
    await vscode.commands.executeCommand("uroc.validate");
  }

  if (failures.length) throw new Error(`${failures.length} integration test(s) failed:\n${failures.join("\n")}`);
}
