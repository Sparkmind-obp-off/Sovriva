import sqlite3
import unittest
from pathlib import Path


class CommerceSchemaTests(unittest.TestCase):
    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        self.connection.execute("PRAGMA foreign_keys = ON")
        migration = Path(__file__).parents[1] / "migrations" / "0001_commerce_core.sql"
        self.connection.executescript(migration.read_text(encoding="utf-8"))

    def tearDown(self):
        self.connection.close()

    def add_workspace(self, workspace_id):
        self.connection.execute(
            "INSERT INTO workspaces (id, name, slug) VALUES (?, ?, ?)",
            (workspace_id, f"Workspace {workspace_id}", workspace_id),
        )

    def test_core_tables_exist(self):
        rows = self.connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()
        tables = {row[0] for row in rows}
        self.assertTrue({
            "workspaces", "workspace_members", "categories", "suppliers",
            "products", "supplier_offers", "approval_requests", "audit_events",
        }.issubset(tables))

    def test_product_requires_valid_workspace_and_nonempty_title(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.connection.execute(
                "INSERT INTO products (id, workspace_id, title, slug, created_by) "
                "VALUES ('p1', 'missing', 'Bottle', 'bottle', 'user1')"
            )
        self.add_workspace("w1")
        with self.assertRaises(sqlite3.IntegrityError):
            self.connection.execute(
                "INSERT INTO products (id, workspace_id, title, slug, created_by) "
                "VALUES ('p2', 'w1', '   ', 'empty', 'user1')"
            )

    def test_supplier_cannot_be_deleted_while_offer_references_it(self):
        self.add_workspace("w1")
        self.connection.execute(
            "INSERT INTO suppliers (id, workspace_id, name) VALUES ('s1', 'w1', 'Supplier One')"
        )
        self.connection.execute(
            "INSERT INTO products (id, workspace_id, title, slug, created_by) "
            "VALUES ('p1', 'w1', 'Bottle', 'bottle', 'user1')"
        )
        self.connection.execute(
            "INSERT INTO supplier_offers (id, workspace_id, product_id, supplier_id, supplier_cost_minor) "
            "VALUES ('o1', 'w1', 'p1', 's1', 2500000)"
        )
        with self.assertRaises(sqlite3.IntegrityError):
            self.connection.execute("DELETE FROM suppliers WHERE id='s1'")

    def test_offer_cannot_cross_workspace_boundaries(self):
        self.add_workspace("w1")
        self.add_workspace("w2")
        self.connection.execute(
            "INSERT INTO suppliers (id, workspace_id, name) VALUES ('s2', 'w2', 'Other Supplier')"
        )
        self.connection.execute(
            "INSERT INTO products (id, workspace_id, title, slug, created_by) "
            "VALUES ('p1', 'w1', 'Bottle', 'bottle', 'user1')"
        )
        with self.assertRaises(sqlite3.IntegrityError):
            self.connection.execute(
                "INSERT INTO supplier_offers (id, workspace_id, product_id, supplier_id, supplier_cost_minor) "
                "VALUES ('o1', 'w1', 'p1', 's2', 2500000)"
            )

    def test_negative_supplier_cost_is_rejected(self):
        self.add_workspace("w1")
        self.connection.execute(
            "INSERT INTO suppliers (id, workspace_id, name) VALUES ('s1', 'w1', 'Supplier One')"
        )
        self.connection.execute(
            "INSERT INTO products (id, workspace_id, title, slug, created_by) "
            "VALUES ('p1', 'w1', 'Bottle', 'bottle', 'user1')"
        )
        with self.assertRaises(sqlite3.IntegrityError):
            self.connection.execute(
                "INSERT INTO supplier_offers (id, workspace_id, product_id, supplier_id, supplier_cost_minor) "
                "VALUES ('o1', 'w1', 'p1', 's1', -1)"
            )


if __name__ == "__main__":
    unittest.main()
