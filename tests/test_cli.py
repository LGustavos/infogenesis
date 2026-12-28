import importlib.util
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "infogenesis.py"
spec = importlib.util.spec_from_file_location("infogenesis", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class ProjectTests(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(module.slugify("Meu Produto Legal!"), "meu-produto-legal")

    def test_init_validate_status_and_approval_gates(self):
        with tempfile.TemporaryDirectory() as tmp:
            args = type("Args", (), {"slug": None, "name": "Produto Teste", "type": "hybrid", "workflow": "full-product", "output": tmp})()
            self.assertEqual(module.init(args), 0)
            project = Path(tmp) / "produto-teste"
            self.assertEqual(module.validate(type("Args", (), {"project": str(project)})()), 0)
            self.assertEqual(module.read_states(project / "09-approvals/decisions.yaml")["opportunity"], "pending")
            self.assertIn("final_delivery", module.GATES)
            self.assertNotIn("marketing_plan", module.GATES)
            self.assertFalse((project / "09-marketing").exists())

if __name__ == "__main__":
    unittest.main()
