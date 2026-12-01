/**
 * Local builds and validation: runs the repository's Makefile targets as VS
 * Code tasks, and `uroc validate --format json` for the Problems panel.
 */
import { execFile } from "child_process";
import * as fs from "fs";
import * as path from "path";
import * as vscode from "vscode";
import { locateLine, parseValidation, ValidationResult } from "./core/findings";

export const MAKE_TARGETS: Record<string, string> = {
  validate: "Validate",
  generate: "Generate tables and diagrams",
  check: "Run all checks",
  "programme-reports": "Programme reports",
  "profile-reports": "Job profile reports",
  report: "PDF report",
  site: "Documentation website",
  setup: "Set up local tools",
};

/** Python interpreter: setting, then the workspace .venv, then python3/python. */
export function pythonPath(root: string): string {
  const configured = vscode.workspace.getConfiguration("uroc").get<string>("pythonPath");
  if (configured) return configured.replace("${workspaceFolder}", root);
  const candidates = [path.join(root, ".venv", "bin", "python"), path.join(root, ".venv", "Scripts", "python.exe")];
  const found = candidates.find((c) => fs.existsSync(c));
  return found ?? (process.platform === "win32" ? "python" : "python3");
}

export function makeTask(root: vscode.WorkspaceFolder, target: string): vscode.Task {
  const task = new vscode.Task(
    { type: "uroc", target },
    root,
    MAKE_TARGETS[target] ?? target,
    "uroc",
    new vscode.ShellExecution("make", [target], { cwd: root.uri.fsPath }),
    [],
  );
  task.presentationOptions = { reveal: vscode.TaskRevealKind.Always, panel: vscode.TaskPanelKind.Shared, clear: true };
  if (target === "check" || target === "validate") task.group = vscode.TaskGroup.Test;
  if (target === "report" || target === "site" || target === "generate") task.group = vscode.TaskGroup.Build;
  return task;
}

export class UrocTaskProvider implements vscode.TaskProvider {
  constructor(private folder: vscode.WorkspaceFolder) {}

  provideTasks(): vscode.Task[] {
    return Object.keys(MAKE_TARGETS).map((t) => makeTask(this.folder, t));
  }

  resolveTask(task: vscode.Task): vscode.Task | undefined {
    const target = task.definition.target as string | undefined;
    return target ? makeTask(this.folder, target) : undefined;
  }
}

function runUroc(root: string, args: string[]): Promise<{ code: number; stdout: string; stderr: string }> {
  return new Promise((resolve) => {
    execFile(pythonPath(root), ["-m", "uroc", ...args], { cwd: root, maxBuffer: 10 * 1024 * 1024 }, (err, stdout, stderr) => {
      const code = err ? (typeof (err as any).code === "number" ? (err as any).code : 127) : 0;
      resolve({ code, stdout, stderr });
    });
  });
}

export async function generate(root: string): Promise<boolean> {
  const r = await runUroc(root, ["generate"]);
  return r.code === 0;
}

export class Validator {
  readonly diagnostics = vscode.languages.createDiagnosticCollection("uroc");
  readonly status = vscode.window.createStatusBarItem(vscode.StatusBarAlignment.Left, 50);
  private running = false;
  private warnedSetup = false;

  constructor(private root: string) {
    this.status.command = "workbench.actions.view.problems";
    this.status.text = "$(robot) URoC";
    this.status.tooltip = "URoC validation: click to open the Problems panel";
    this.status.show();
  }

  dispose(): void {
    this.diagnostics.dispose();
    this.status.dispose();
  }

  async run(): Promise<ValidationResult | undefined> {
    if (this.running) return undefined;
    this.running = true;
    this.status.text = "$(sync~spin) URoC";
    try {
      const r = await runUroc(this.root, ["validate", "--format", "json"]);
      let result: ValidationResult;
      try {
        result = parseValidation(r.stdout);
      } catch {
        this.status.text = "$(warning) URoC: tools missing";
        if (!this.warnedSetup) {
          this.warnedSetup = true;
          const pick = await vscode.window.showWarningMessage(
            `URoC validation could not run with ${pythonPath(this.root)}. Set up the local tools?`,
            "Run make setup",
            "Open settings",
          );
          if (pick === "Run make setup") vscode.commands.executeCommand("uroc.setup");
          if (pick === "Open settings") vscode.commands.executeCommand("workbench.action.openSettings", "uroc.pythonPath");
        }
        return undefined;
      }
      this.publish(result);
      return result;
    } finally {
      this.running = false;
    }
  }

  private publish(result: ValidationResult): void {
    this.diagnostics.clear();
    const byFile = new Map<string, vscode.Diagnostic[]>();
    for (const f of result.findings) {
      const abs = path.join(this.root, f.path);
      let lines: string[] = [];
      try {
        if (fs.statSync(abs).isFile()) lines = fs.readFileSync(abs, "utf8").split(/\r?\n/);
      } catch {
        /* folder or missing file: report on line 1 */
      }
      const line = locateLine(lines, f);
      const len = lines[line]?.length ?? 0;
      const d = new vscode.Diagnostic(
        new vscode.Range(line, 0, line, Math.max(len, 1)),
        f.message,
        f.level === "error" ? vscode.DiagnosticSeverity.Error : vscode.DiagnosticSeverity.Warning,
      );
      d.source = "uroc";
      const target = fs.existsSync(abs) && fs.statSync(abs).isDirectory() ? path.join(abs, "README.md") : abs;
      byFile.set(target, [...(byFile.get(target) ?? []), d]);
    }
    for (const [file, diags] of byFile) this.diagnostics.set(vscode.Uri.file(file), diags);
    const errors = result.findings.filter((f) => f.level === "error").length;
    const warnings = result.findings.length - errors;
    this.status.text =
      errors || warnings ? `$(error) ${errors} $(warning) ${warnings} URoC` : `$(pass) URoC: ${result.items} items OK`;
  }
}
