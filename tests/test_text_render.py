"""Deterministic text rendering (replaces langchain_core PromptTemplate on the runtime path)."""
import unittest

from zovrena.agents.text import TemplateError, render


class RenderTests(unittest.TestCase):
    def test_named_fields_are_substituted(self):
        self.assertEqual(render("Halo {name}, skor {score}/100", name="Budi", score=72), "Halo Budi, skor 72/100")

    def test_escaped_braces_are_literal(self):
        self.assertEqual(render("{{literal}} {x}", x=1), "{literal} 1")

    def test_missing_variable_fails_closed(self):
        with self.assertRaises(TemplateError):
            render("{a} {b}", a=1)

    def test_attribute_and_index_access_is_rejected(self):
        for template in ("{x.__class__}", "{x[0]}", "{x!r}", "{x:>10}", "{}", "{0}"):
            with self.subTest(template=template), self.assertRaises(TemplateError):
                render(template, x="abc")

    def test_values_are_never_reinterpreted_as_templates(self):
        # User-controlled text (e.g. a product title) containing braces must stay literal.
        self.assertEqual(render("Riset '{title}'", title="{decision} {__import__}"), "Riset '{decision} {__import__}'")

    def test_matches_previous_langchain_prompt_template_output(self):
        try:
            from langchain_core.prompts import PromptTemplate
        except ImportError:  # optional dependency in this check only
            self.skipTest("langchain_core not installed")
        template = "Supplier {name}: skor {score}/100; {verdict}. Item wajib: {missing}."
        values = {"name": "PT A", "score": 75, "verdict": "ok", "missing": "tidak ada"}
        self.assertEqual(render(template, **values), PromptTemplate.from_template(template).format(**values))


if __name__ == "__main__":
    unittest.main()
