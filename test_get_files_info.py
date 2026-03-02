# calculator/tests.py
import unittest
import functions.get_files_info;

class TestGetFiles(unittest.TestCase):
    def test_get_files_info_here(self):
        print()
        print(get_files_info.get_files_info("calculator","."))
    def test_det_files_negative(self):
        print(get_files_info.get_files_info("calculator","pkg"))
        print()
    def test_files_bin(self):
        print(get_files_info.get_files_info("calculator", "/bin"))
        print()
    def test_get_files_bin(self):
        print(get_files_info.get_files_info("calculator", "../"))
        print()
if __name__ == "__main__":
    unittest.main()
