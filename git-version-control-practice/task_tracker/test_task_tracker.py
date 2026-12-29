import unittest

from task_tracker import add_task, complete_task


class TaskTrackerTests(unittest.TestCase):
    def test_add_task_strips_whitespace(self):
        tasks = []
        add_task(tasks, "  Study Git  ")
        self.assertEqual(tasks[0], {"title": "Study Git", "done": False})

    def test_add_task_rejects_empty_title(self):
        with self.assertRaises(ValueError):
            add_task([], "   ")

    def test_complete_task_marks_task_done(self):
        tasks = [{"title": "Practice commits", "done": False}]
        complete_task(tasks, 1)
        self.assertTrue(tasks[0]["done"])

    def test_complete_task_rejects_invalid_number(self):
        with self.assertRaises(IndexError):
            complete_task([], 1)


if __name__ == "__main__":
    unittest.main()
