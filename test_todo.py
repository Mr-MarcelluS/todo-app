import unittest
from todo import TodoList

class TestTodoList(unittest.TestCase):
    def test_add_task(self):
        todo = TodoList()
        todo.add("Buy milk")
        self.assertEqual(todo.tasks, ["Buy milk"])

    def test_view_tasks(self):
        todo = TodoList()
        todo.add("Buy milk")
        todo.add("Read")
        self.assertEqual(todo.view(), ["Buy milk", "Read"])

    def test_delete_task(self):
        todo = TodoList()
        todo.add("Buy milk")
        todo.add("Read")
        todo.delete("Buy milk")
        self.assertEqual(todo.view(), ["Read"])

    def test_empty_task(self):
        todo = TodoList()
        for title in ("", "   "):
            with self.assertRaises(ValueError):
                todo.add(title)
        self.assertEqual(todo.tasks, [])
