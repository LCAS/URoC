/**
 * Runs the integration tests inside a downloaded VS Code, opened on the
 * repository, with the Red Hat YAML extension (a declared dependency) installed.
 */
import { spawnSync } from "child_process";
import * as path from "path";
import { downloadAndUnzipVSCode, resolveCliArgsFromVSCodeExecutablePath, runTests } from "@vscode/test-electron";

async function main() {
  const extensionDevelopmentPath = path.resolve(__dirname, "../../..");
  const extensionTestsPath = path.resolve(__dirname, "./suite");
  const workspace = path.resolve(extensionDevelopmentPath, "../..");
  const vscodeExecutablePath = await downloadAndUnzipVSCode("stable");
  const [cli, ...args] = resolveCliArgsFromVSCodeExecutablePath(vscodeExecutablePath);
  const install = spawnSync(cli, [...args, "--install-extension", "redhat.vscode-yaml"], { encoding: "utf8", stdio: "inherit", shell: process.platform === "win32" });
  if (install.status !== 0) throw new Error("could not install redhat.vscode-yaml");
  await runTests({
    vscodeExecutablePath,
    extensionDevelopmentPath,
    extensionTestsPath,
    launchArgs: [workspace, "--skip-welcome", "--disable-workspace-trust"],
  });
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
