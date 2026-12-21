"""Initial tests for the TraceGuard repository foundation."""

import unittest
from pathlib import Path

import traceguard


PROJECT_ROOT = Path(__file__).resolve().parents[2]


class FoundationTests(unittest.TestCase):
    def test_package_version_is_defined(self):
        self.assertEqual(traceguard.__version__, "0.1.0")

    def test_readme_exists(self):
        self.assertTrue((PROJECT_ROOT / "README.md").is_file())

    def test_product_requirements_exist(self):
        self.assertTrue((PROJECT_ROOT / "docs" / "PRD.md").is_file())

    def test_architecture_document_exists(self):
        self.assertTrue(
            (PROJECT_ROOT / "docs" / "architecture" / "system-overview.md").is_file()
        )

    def test_pyproject_exists(self):
        self.assertTrue((PROJECT_ROOT / "pyproject.toml").is_file())


if __name__ == "__main__":
    unittest.main()
