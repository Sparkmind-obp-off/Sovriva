"""D1 adapter regressions found in the real Pyodide runtime (pywrangler dev, workers SDK 1.9.x)."""
import unittest

from zovrena.infra.db import D1Database


class _Wrapped:  # mimics workers.rpc._BindingWrapper
    def __init__(self, raw):
        self._binding = raw


class D1AdapterTests(unittest.TestCase):
    def test_unwraps_sdk_binding_wrapper(self):
        raw = object()
        self.assertIs(D1Database(_Wrapped(raw))._db, raw)
        self.assertIs(D1Database(raw)._db, raw)

    def test_rows_from_python_list_of_mappings(self):
        class JsNull:  # stand-in for pyodide JsNull
            pass
        rows = D1Database(object())._rows([{"a": 1, "b": "x"}, {"a": JsNull(), "b": None}])
        self.assertEqual(rows, [{"a": 1, "b": "x"}, {"a": None, "b": None}])
        self.assertEqual(D1Database(object())._rows(None), [])


if __name__ == "__main__":
    unittest.main()
