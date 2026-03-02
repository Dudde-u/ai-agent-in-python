# calculator/tests.py
import unittest
import functions.get_file_content;

class TestGetFiles(unittest.TestCase):
    def test_get_files_info_here(self):
        print()
        print(functions.get_file_content.get_file_content("calculator","main.py"))
    def test_det_files_negative(self):
        print(functions.get_file_content.get_file_content("calculator","pkg/calculator.py"))
        print()
    def test_files_bin(self):
        print(functions.get_file_content.get_file_content("calculator", "/bin/cat"))
        print()
    def test_get_files_bin(self):
        print(functions.get_file_content.get_file_content("calculator", "pkg/does_not_exist.py"))
        print()

    def test_get_files_bin(self):
        print(functions.get_file_content.get_file_content(".", "lorem.txt"))
if __name__ == "__main__":
    unittest.main()
