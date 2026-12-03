"""Deterministic, safe text rendering for agent narratives (no LLM, no LangChain).

Replaces the previous ``langchain_core.prompts.PromptTemplate`` usage, which was only
used as an f-string-style formatter. The supported syntax is the strict subset that
PromptTemplate's default ``f-string`` format accepted in our templates:

- ``{name}`` where ``name`` is a Python identifier;
- ``{{`` / ``}}`` for literal braces.

Rejected (``TemplateError``): positional fields, attribute/index access
(``{x.attr}``, ``{x[0]}``), conversions (``{x!r}``), format specs (``{x:>10}``) and
missing variables. Values are inserted verbatim with ``str()`` and are never
re-interpreted as templates, so operator/customer-supplied text containing braces
stays literal.
"""
from __future__ import annotations

from string import Formatter

_FORMATTER = Formatter()


class TemplateError(ValueError):
    """Template syntax or variable error (programming error, fails closed)."""


def render(template: str, **variables) -> str:
    parts: list[str] = []
    try:
        parsed = list(_FORMATTER.parse(template))
    except ValueError as exc:  # unbalanced braces
        raise TemplateError(f"template_syntax:{exc}") from exc
    for literal, field, spec, conversion in parsed:
        parts.append(literal)
        if field is None:
            continue
        if not field.isidentifier() or spec or conversion:
            raise TemplateError(f"template_field_not_allowed:{field!r}")
        if field not in variables:
            raise TemplateError(f"template_variable_missing:{field}")
        parts.append(str(variables[field]))
    return "".join(parts)
