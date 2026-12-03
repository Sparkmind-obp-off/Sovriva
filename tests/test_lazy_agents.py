"""Agent engine must load LangGraph lazily: non-agent routes never import it."""
import subprocess
import sys
import unittest
from pathlib import Path

SRC = str(Path(__file__).parents[1] / "src")


def _run(code: str) -> str:
    return subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True,
                          env={"PYTHONPATH": SRC}).stdout.strip()


class LazyLoadTests(unittest.TestCase):
    def test_app_and_pages_import_without_langgraph(self):
        out = _run("import sys; import zovrena.http.app, zovrena.web.pages, zovrena.agents.engine as e; "
                   "print(len(e.WORKFLOWS), any(m.startswith(('langgraph','langchain')) for m in sys.modules))")
        self.assertEqual(out, "6 False")

    def test_running_a_workflow_loads_langgraph(self):
        out = _run(
            "import asyncio, sys\n"
            "from zovrena.agents.engine import Deps, run_workflow\n"
            "async def metrics(): return {'orders_total': 0, 'products_published': 0, 'pending_approvals': 0, 'stale_offers': 0}\n"
            "r = asyncio.run(run_workflow('performance_analysis', {}, Deps(allowed_tools=frozenset({'metrics_read'}), tools={'metrics_read': metrics}, settings={})))\n"
            "print(r['status'], 'langgraph' in sys.modules)")
        self.assertEqual(out.split()[-1], "True")

    def test_workflow_text_does_not_load_langchain_prompts(self):
        # langchain_core itself is a hard dependency of langgraph; only the prompt layer is avoidable.
        out = _run(
            "import asyncio, sys\n"
            "from zovrena.agents.engine import Deps, run_workflow\n"
            "async def sup(i): return {'id': i, 'name': 'S', 'status': 'draft'}\n"
            "r = asyncio.run(run_workflow('supplier_evaluation', {'supplier_id': 's1', 'checklist': {}}, "
            "Deps(allowed_tools=frozenset({'supplier_read'}), tools={'supplier_read': sup}, settings={})))\n"
            "print(r['status'], 'langchain_core.prompts' in sys.modules)")
        self.assertEqual(out.split()[-1], "False")

    def test_provider_modules_import_without_network_or_langchain(self):
        out = _run("import sys; import zovrena.providers.gateway, zovrena.providers.mock; "
                   "print(any(m.startswith(('langgraph','langchain','httpx','requests')) for m in sys.modules))")
        self.assertEqual(out, "False")


if __name__ == "__main__":
    unittest.main()
