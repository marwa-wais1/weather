import unittest
from unittest.mock import patch
from utils import get_screen_dimensions

class TestUtils(unittest.TestCase):
    @patch('tkinter.Tk')
    def test_get_screen_dimensions(self, MockTk):
        mock_root = MockTk.return_value
        mock_root.winfo_screenwidth.return_value = 1920
        mock_root.winfo_screenheight.return_value = 1080

        width, height = get_screen_dimensions()

        mock_root.update_idletasks.assert_called_once()
        mock_root.winfo_screenwidth.assert_called_once()
        mock_root.winfo_screenheight.assert_called_once()
        mock_root.destroy.assert_called_once()

        self.assertEqual(width, 1920)
        self.assertEqual(height, 1080)

if __name__ == '__main__':
    unittest.main()