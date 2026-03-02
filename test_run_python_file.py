# test_run_python_file.py
import unittest
import functions.run_python_file as rpf

class TestRunPythonFile(unittest.TestCase):
    def test_main_no_args(self):
        print(rpf.run_python_file("calculator", "main.py"))

    def test_main_with_args(self):
        print(rpf.run_python_file("calculator", "main.py", ["3 + 5"]))

    def test_run_tests(self):
        print(rpf.run_python_file("calculator", "tests.py"))

    def test_outside_working_dir(self):
        print(rpf.run_python_file("calculator", "../main.py"))

    def test_nonexistent_file(self):
        print(rpf.run_python_file("calculator", "nonexistent.py"))

    def test_non_python_file(self):
        print(rpf.run_python_file("calculator", "lorem.txt"))

if __name__ == "__main__":
    unittest.main()
