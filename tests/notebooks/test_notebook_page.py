import base64
import json
from pathlib import Path
import re
import subprocess
import tempfile
import textwrap
import unittest


ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "catalog" / "notebooks" / "devkit-ai-strata" / "index.html"
PAGES_WORKFLOW = ROOT / ".github" / "workflows" / "notebooks-deploy-pages.yml"


class NotebookPageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = PAGE.read_text(encoding="utf-8")
        cls.script = cls.html.split("<script>", 1)[1].split("</script>", 1)[0]

    def test_settings_persist_but_kaggle_credentials_do_not(self):
        self.assertRegex(self.html, r'<input id="token" type="password"')
        self.assertNotRegex(self.html, r'id="(?:username|api-key)"')
        save_start = self.script.index("function saveSettings() {")
        save_end = self.script.index("\nfunction restoreSettings()", save_start)
        save_function = self.script[save_start:save_end]
        self.assertIn("localStorage.setItem", save_function)
        self.assertNotIn("tokenInput", save_function)
        self.assertNotIn("apiToken", save_function)
        self.assertNotIn("CUSTOM_API_KEY", save_function)
        self.assertIn("Never saved.", self.html)

    def test_textboxes_are_cleared_on_load_and_pageshow(self):
        self.assertNotIn("placeholder=", self.html)
        self.assertNotIn('value="qwen4-35b-a3b"', self.html)
        self.assertNotIn('value="Balanced"', self.html)
        self.assertNotIn("slugInput.value = DEFAULT_KERNEL_SLUG;", self.script)
        clear_start = self.script.index("function clearTextboxes() {")
        clear_end = self.script.index("\nfunction runtimeSettings()", clear_start)
        clear_function = self.script[clear_start:clear_end]
        for input_id in (
            "tokenInput",
            "kaggleUsernameInput",
            "slugInput",
            "customFamilyInput",
            "customModelInput",
            "portInput",
            "dataDirInput",
        ):
            self.assertIn(f"{input_id}.value = \"\";", clear_function)
        self.assertIn('window.addEventListener("pageshow", clearTextboxes);', self.script)

    def test_notebook_configuration_is_loaded_from_the_notebook_worker(self):
        config = PAGE.parent / "worker" / "worker-config.js"
        self.assertIn('<script src="./worker/worker-config.js"></script>', self.html)
        self.assertIn(
            'https://devkit-ai-strata.tpc-pascal.workers.dev/',
            config.read_text(encoding="utf-8"),
        )
        self.assertNotIn('id="worker-url"', self.html)
        self.assertNotIn("Proxy Worker:", self.html)

    def test_launch_flow_separates_target_runtime_and_push_steps(self):
        step_ids = re.findall(r'<li class="step [^"]*" data-step="(\d+)">', self.html)
        self.assertEqual(step_ids, [str(number) for number in range(1, 8)])

        def step_markup(number):
            match = re.search(
                rf'<li class="step [^"]*" data-step="{number}">(.*?)</li>',
                self.html,
                re.DOTALL,
            )
            self.assertIsNotNone(match)
            return match.group(1)

        self.assertIn('id="kaggle-username"', step_markup(2))
        self.assertIn('id="slug"', step_markup(2))
        self.assertIn('id="preset"', step_markup(3))
        self.assertIn('id="multi-gpu"', step_markup(3))
        self.assertIn('id="context-size"', step_markup(4))
        self.assertIn('id="port"', step_markup(4))
        self.assertIn("Leave blank to use port 8090.", step_markup(4))
        self.assertIn('id="data-dir"', step_markup(4))
        self.assertIn('id="token"', step_markup(5))
        self.assertIn('id="check-status-btn"', step_markup(5))
        self.assertIn('id="push-btn"', step_markup(5))

    def test_worker_validates_requests_and_proxies_status_and_push(self):
        worker_path = PAGE.parent / "worker" / "worker.js"
        worker_source = worker_path.read_text(encoding="utf-8").replace(
            "export default {", "const worker = {", 1
        )
        runner = worker_source + r"""
const calls = [];
let upstreamStatus = 200;
let failUpstream = false;
globalThis.fetch = async (url, init) => {
  if (failUpstream) throw new Error("upstream unavailable");
  calls.push({url, method: init.method, authorization: init.headers.Authorization, body: init.body});
  return new Response(JSON.stringify({ok: true}), {
    status: upstreamStatus,
    headers: {"Content-Type": "application/json"},
  });
};
async function request(path, method = "GET", headers = {}, body) {
  const requestHeaders = {"Origin": "https://tpc-pascal.github.io", ...headers};
  return worker.fetch(new Request("https://worker.example" + path, {
    method,
    headers: requestHeaders,
    ...(body === undefined ? {} : {body}),
  }));
}
(async () => {
  const options = await request("/status", "OPTIONS");
  const invalidOrigin = await worker.fetch(new Request("https://worker.example/status", {
    headers: {"Origin": "https://attacker.example"},
  }));
  const invalidOwner = await request("/status?owner=bad%2Fowner&slug=valid-slug", "GET", {
    "Authorization": "Bearer token",
  });
  const missingAuth = await request("/status?owner=valid-owner&slug=valid-slug");
  upstreamStatus = 404;
  const missingKernel = await request("/status?owner=valid-owner&slug=valid-slug", "GET", {
    "Authorization": "Bearer token",
  });
  upstreamStatus = 201;
  const pushed = await request("/push", "POST", {
    "Authorization": "Bearer token",
    "Content-Type": "application/json",
  }, '{"slug":"valid-slug"}');
  failUpstream = true;
  const networkError = await request("/push", "POST", {"Authorization": "Bearer token"}, "{}");
  const results = {
    options: {status: options.status, methods: options.headers.get("Access-Control-Allow-Methods")},
    invalidOrigin: invalidOrigin.status,
    invalidOwner: invalidOwner.status,
    missingAuth: missingAuth.status,
    missingKernel: {
      status: missingKernel.status,
      upstream: missingKernel.headers.get("X-Proxy-Upstream"),
      cache: missingKernel.headers.get("Cache-Control"),
    },
    pushed: {status: pushed.status, upstream: pushed.headers.get("X-Proxy-Upstream")},
    networkError: networkError.status,
    calls,
  };
  process.stdout.write(JSON.stringify(results));
})();
"""
        result = subprocess.run(
            ["node", "-e", runner],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        output = json.loads(result.stdout)
        self.assertEqual(output["options"]["status"], 204)
        self.assertIn("GET, POST, OPTIONS", output["options"]["methods"])
        self.assertEqual(output["invalidOrigin"], 403)
        self.assertEqual(output["invalidOwner"], 400)
        self.assertEqual(output["missingAuth"], 401)
        self.assertEqual(output["missingKernel"]["status"], 404)
        self.assertEqual(output["missingKernel"]["upstream"], "kaggle")
        self.assertEqual(output["missingKernel"]["cache"], "no-store")
        self.assertEqual(output["pushed"]["status"], 201)
        self.assertEqual(output["pushed"]["upstream"], "kaggle")
        self.assertEqual(output["networkError"], 502)
        self.assertEqual(len(output["calls"]), 2)
        self.assertEqual(
            output["calls"][0]["url"],
            "https://www.kaggle.com/api/v1/kernels/status/valid-owner/valid-slug",
        )
        self.assertEqual(output["calls"][0]["method"], "GET")
        self.assertEqual(output["calls"][1]["url"], "https://www.kaggle.com/api/v1/kernels/push")
        self.assertEqual(output["calls"][1]["method"], "POST")
        self.assertEqual(output["calls"][1]["body"], '{"slug":"valid-slug"}')

    def test_existing_kernel_requires_confirmation_and_status_404_must_come_from_kaggle(self):
        self.assertIn("if (remoteCheck.exists && !confirmUpdateInput.checked)", self.script)
        self.assertIn('response.headers.get("X-Proxy-Upstream") === "kaggle"', self.script)
        self.assertIn("Check Kaggle status again before pushing", self.script)

    def test_runtime_settings_are_applied_to_the_notebook_configuration_cell(self):
        start = self.script.index("function applyRuntimeSettings(")
        end = self.script.index("\nfunction targetKey", start)
        helper = self.script[start:end]
        settings = {
            "preset": "custom",
            "customFamily": "example-family",
            "customModel": "Balanced",
            "useMultiGpu": False,
            "contextSize": "32k",
            "visionMode": "cpu",
            "kvCache": "int8",
            "port": 9090,
            "dataDir": "/tmp/custom data",
        }
        runner = (
            helper
            + "\nconst notebook = {cells: [{cell_type: 'code', id: 'kaggle-sec3-code', source: ["
            + "\n  'PRESET = \"auto\"\\n', 'CUSTOM_FAMILY = \"default\"\\n',"
            + "\n  'CUSTOM_MODEL = \"default\"\\n', 'USE_MULTI_GPU = True\\n',"
            + "\n  'CONTEXT_SIZE = \"auto\"\\n', 'VISION_MODE = \"off\"\\n',"
            + "\n  'KV_CACHE = \"auto\"\\n', 'PORT = 8090\\n',"
            + "\n  'DATA_DIR = BEST_DATA_DIR\\n', 'USE_API_KEY = True\\n',"
            + "\n  'CUSTOM_API_KEY = \"\"\\n'"
            + "\n]}]};"
            + "\nconst settings = "
            + json.dumps(settings)
            + ";"
            + "\nconst output = applyRuntimeSettings(notebook, settings);"
            + "\nprocess.stdout.write(output.cells[0].source);"
        )
        result = subprocess.run(
            ["node", "-e", runner],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('PRESET = "custom"', result.stdout)
        self.assertIn('CUSTOM_FAMILY = "example-family"', result.stdout)
        self.assertIn("USE_MULTI_GPU = False", result.stdout)
        self.assertIn('CONTEXT_SIZE = "32k"', result.stdout)
        self.assertIn('DATA_DIR = "/tmp/custom data"', result.stdout)
        self.assertIn("USE_API_KEY = True", result.stdout)
        self.assertIn('CUSTOM_API_KEY = ""', result.stdout)

    def test_generated_local_cli_patches_runtime_settings(self):
        start = self.script.index("const cliBtn = document.getElementById(\"cli-btn\");")
        generator = self.script[start:]
        settings = {
            "preset": "custom",
            "customFamily": "example-family",
            "customModel": "Balanced",
            "useMultiGpu": False,
            "contextSize": "32k",
            "visionMode": "cpu",
            "kvCache": "int8",
            "port": 9090,
            "dataDir": "/tmp/custom data",
        }
        runner = (
            "const elements = new Map();"
            + "\nfor (const id of ['cli-btn', 'local-cli-link', 'cli-output', 'cli-username', 'cli-status', 'kaggle-username', 'slug'])"
            + "\n  elements.set(id, {value: '', textContent: '', addEventListener(name, handler) { this.handler = handler; }});"
            + "\nglobalThis.document = {getElementById(id) { return elements.get(id); }};"
            + "\nconst DEFAULT_KERNEL_SLUG = 'example-kernel';"
            + "\nconst NOTEBOOK_RAW_URL = 'https://example.test/notebook.ipynb';"
            + "\nconst kaggleUsernameInput = {value: 'test-user'};"
            + "\nconst slugInput = {value: 'example-kernel'};"
            + "\nfunction validOwner(value) { return /^[A-Za-z0-9_-]{1,50}$/.test(value); }"
            + "\nfunction validSlug(value) { return /^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(value); }"
            + "\nfunction runtimeSettings() { return "
            + json.dumps(settings)
            + "; }"
            + "\nfunction openStep() {}"
            + "\n"
            + generator
            + "\n(async () => { await elements.get('cli-btn').handler(); process.stdout.write(elements.get('cli-output').textContent); })();"
        )
        generated = subprocess.run(
            ["node", "-e", runner],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(generated.returncode, 0, generated.stderr)
        self.assertIn("kaggle kernels push -p", generated.stdout)
        self.assertNotIn("KGAT_", generated.stdout)
        patch_match = re.search(
            r"python3 - \"\$kdir/notebook\.ipynb\" '([A-Za-z0-9+/=]+)' <<'PY'\n(.*?)\nPY\n",
            generated.stdout,
            re.DOTALL,
        )
        self.assertIsNotNone(patch_match)

        with tempfile.TemporaryDirectory() as temp_dir:
            notebook_path = Path(temp_dir) / "notebook.ipynb"
            notebook_path.write_text(
                json.dumps(
                    {
                        "cells": [
                            {
                                "cell_type": "code",
                                "id": "kaggle-sec3-code",
                                "source": [
                                    'PRESET = "auto"\n',
                                    'CUSTOM_FAMILY = "default"\n',
                                    'CUSTOM_MODEL = "default"\n',
                                    "USE_MULTI_GPU = True\n",
                                    'CONTEXT_SIZE = "auto"\n',
                                    'VISION_MODE = "off"\n',
                                    'KV_CACHE = "auto"\n',
                                    "PORT = 8090\n",
                                    "DATA_DIR = BEST_DATA_DIR\n",
                                    "USE_API_KEY = True\n",
                                    'CUSTOM_API_KEY = ""\n',
                                ],
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            patched = subprocess.run(
                [
                    "python3",
                    "-c",
                    patch_match.group(2),
                    str(notebook_path),
                    patch_match.group(1),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(patched.returncode, 0, patched.stderr)
            source = "".join(json.loads(notebook_path.read_text())["cells"][0]["source"])
            self.assertIn('CUSTOM_MODEL = "Balanced"', source)
            self.assertIn("USE_MULTI_GPU = False", source)
            self.assertIn('DATA_DIR = "/tmp/custom data"', source)
            self.assertIn("USE_API_KEY = True", source)

    def test_successful_push_clears_the_pasted_token(self):
        failed_response = self.script.index("if (!pushRes.ok)")
        clear_token = self.script.index('tokenInput.value = "";', failed_response)
        self.assertGreater(clear_token, failed_response)
        self.assertIn("credentials = null;", self.script[clear_token:])

    def test_legacy_and_token_only_credentials_select_their_auth_modes(self):
        start = self.script.index("function parseCredentials(raw, usernameOverride = \"\") {")
        end = self.script.index("\nfunction validSlug", start)
        parser = self.script[start:end]
        auth_start = self.script.index("function basicAuth(username, key) {")
        auth_end = self.script.index('\ncheckStatusBtn.addEventListener("click"', auth_start)
        auth_helpers = self.script[auth_start:auth_end]
        runner = (
            parser
            + "\n"
            + auth_helpers
            + "\nlet input = '';"
            + "\nprocess.stdin.setEncoding('utf8');"
            + "\nprocess.stdin.on('data', (chunk) => input += chunk);"
            + "\nprocess.stdin.on('end', () => {"
            + "\n  const { raw, username } = JSON.parse(input);"
            + "\n  try {"
            + "\n    const credentials = parseCredentials(raw, username);"
            + "\n    process.stdout.write(JSON.stringify({ credentials, authorization: authorizationHeader(credentials) }));"
            + "\n  } catch (error) {"
            + "\n    process.stdout.write(JSON.stringify({ error: error.message }));"
            + "\n  }"
            + "\n});"
        )

        def parse(raw, username=""):
            result = subprocess.run(
                ["node", "-e", runner],
                input=json.dumps({"raw": raw, "username": username}),
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)

        legacy = parse('{"username":"legacy-user","key":"legacy-key"}')
        self.assertEqual(
            legacy["credentials"],
            {"username": "legacy-user", "key": "legacy-key", "authType": "basic"},
        )
        self.assertEqual(
            legacy["authorization"],
            "Basic " + base64.b64encode(b"legacy-user:legacy-key").decode("ascii"),
        )

        token_only = parse('{"token":"KGAT_test-token"}', "token-user")
        self.assertEqual(
            token_only["credentials"],
            {"username": "token-user", "apiToken": "KGAT_test-token", "authType": "bearer"},
        )
        self.assertEqual(token_only["authorization"], "Bearer KGAT_test-token")

        raw_token = parse("KGAT_test-token", "token-user")
        self.assertEqual(raw_token["authorization"], "Bearer KGAT_test-token")
        self.assertEqual(
            parse('{"token":"KGAT_test-token"}'),
            {"error": "Enter your Kaggle username when using a token-only API credential."},
        )

    def test_pages_workflow_stages_each_page_and_its_assets(self):
        workflow = PAGES_WORKFLOW.read_text(encoding="utf-8")
        marker = "      - name: Stage notebook pages\n        shell: bash\n        run: |\n"
        script = textwrap.dedent(
            workflow.split(marker, 1)[1].split("\n      - name: Configure Pages", 1)[0]
        )

        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            notebooks = root / "catalog" / "notebooks"
            pages = {
                "devkit-ai-strata": "assets/launch.css",
                "future-notebook": "assets/site.css",
            }
            for slug, asset in pages.items():
                folder = notebooks / slug
                folder.mkdir(parents=True)
                (folder / "index.html").write_text(slug, encoding="utf-8")
                if slug == "devkit-ai-strata":
                    worker = folder / "worker"
                    worker.mkdir()
                    (worker / "worker-config.js").write_text(
                        "window.EXTENSIONS_KAGGLE_WORKER_URL = 'https://worker.example';",
                        encoding="utf-8",
                    )
                asset_path = folder / asset
                asset_path.parent.mkdir(parents=True, exist_ok=True)
                asset_path.write_text(slug, encoding="utf-8")

            notebook_only = notebooks / "ipynb-only"
            notebook_only.mkdir()
            (notebook_only / "notebook.ipynb").write_text("{}", encoding="utf-8")

            result = subprocess.run(
                ["bash", "-c", script],
                cwd=root,
                capture_output=True,
                text=True,
                check=False,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            for slug, asset in pages.items():
                destination = root / "site" / "catalog" / "notebooks" / slug
                self.assertEqual((destination / "index.html").read_text(), slug)
                self.assertEqual((destination / asset).read_text(), slug)
            self.assertEqual(
                (
                    root
                    / "site"
                    / "catalog"
                    / "notebooks"
                    / "devkit-ai-strata"
                    / "worker"
                    / "worker-config.js"
                ).read_text(),
                "window.EXTENSIONS_KAGGLE_WORKER_URL = 'https://worker.example';",
            )
            self.assertFalse((root / "site" / "catalog" / "notebooks" / "ipynb-only").exists())

    def test_pages_workflow_fails_when_no_pages_exist(self):
        workflow = PAGES_WORKFLOW.read_text(encoding="utf-8")
        marker = "      - name: Stage notebook pages\n        shell: bash\n        run: |\n"
        script = textwrap.dedent(
            workflow.split(marker, 1)[1].split("\n      - name: Configure Pages", 1)[0]
        )

        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "catalog" / "notebooks").mkdir(parents=True)
            result = subprocess.run(
                ["bash", "-c", script],
                cwd=root,
                capture_output=True,
                text=True,
                check=False,
            )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("No notebook pages found", result.stderr)


if __name__ == "__main__":
    unittest.main()
