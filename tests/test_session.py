"""Exercise the standard planner and alternate starts without opening a GUI."""
import importlib
import os
from pathlib import Path
import sqlite3
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch


class FakeWindow:
    def geometry(self, _size):
        pass

    def title(self, _title):
        pass


class SessionTest(unittest.TestCase):
    def test_existing_database_is_preserved_and_sessions_are_isolated(self):
        ctk = SimpleNamespace(CTk=FakeWindow, set_appearance_mode=lambda *_: None,
                              set_default_color_theme=lambda *_: None)
        with patch.dict("sys.modules", {"customtkinter": ctk}):
            main = importlib.import_module("main")
            alternate = importlib.import_module("ctk")
            legacy = importlib.import_module("chatgpttkinter")
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp, "material.db")
            with sqlite3.connect(path) as old:
                old.execute("CREATE TABLE old_user_data (note TEXT)")
                old.execute("INSERT INTO old_user_data VALUES ('preserve me')")
            previous = os.getcwd()
            connections = []
            try:
                os.chdir(temp)
                with patch.object(main.App, "createGUI"):
                    first = main.App()
                    second = main.App()
                connections.extend((first.conn, second.conn))
                first.optionmenu = SimpleNamespace(get=lambda: "Kohte")
                with patch.object(first, "return_data_obj"), patch.object(first, "return_data_mats"):
                    first.add_to_total()
                    first.add_to_total()
                self.assertEqual(first.cursor.execute(
                    "SELECT anzahl FROM Gesamt WHERE mat = 'Heringe'").fetchone(), (16,))
                self.assertEqual(second.cursor.execute(
                    "SELECT COUNT(*) FROM Gesamt").fetchone(), (0,))
                for name in (alternate.__name__, legacy.__name__):
                    self.assertNotIn("DROP TABLE", Path(__file__).resolve().parents[1]
                                     .joinpath(name + ".py").read_text())
                with sqlite3.connect(path) as old:
                    self.assertEqual(old.execute("SELECT note FROM old_user_data").fetchone(),
                                     ("preserve me",))
            finally:
                for connection in connections:
                    connection.close()
                os.chdir(previous)


if __name__ == "__main__":
    unittest.main()
