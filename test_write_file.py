
# calculator/tests.py
import unittest
import functions.write_file as write;

class TestGetFiles(unittest.TestCase):
    def test_get_files_info_here(self):
        print(write.write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    def test_files_bin(self):
        print(write.write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    def test_get_files_bin(self):
        print(write.write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

if __name__ == "__main__":
    unittest.main()
