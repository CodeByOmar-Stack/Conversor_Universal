import os
import unittest
import shutil
from PIL import Image
from converters import image_converter, archive_converter, utils # video/doc might need specific envs, we'll try to test basic ones

class TestConverters(unittest.TestCase):
    def setUp(self):
        self.test_dir = "test_data"
        os.makedirs(self.test_dir, exist_ok=True)
        
        # Create dummy image
        self.img_path = os.path.join(self.test_dir, "test.png")
        img = Image.new('RGB', (100, 100), color = 'red')
        img.save(self.img_path)
        
        # Create dummy text file
        self.txt_path = os.path.join(self.test_dir, "test.txt")
        with open(self.txt_path, 'w') as f:
            f.write("Hello World")
            
        # Create dummy archive (zip of the text file)
        self.zip_path = shutil.make_archive(os.path.join(self.test_dir, "test_archive"), 'zip', self.test_dir)

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_utils_detection(self):
        self.assertEqual(utils.get_file_category(self.img_path), "image")
        self.assertEqual(utils.get_file_category(self.txt_path), "document")
        # zip_path has extension .zip
        self.assertEqual(utils.get_file_category(self.zip_path), "archive")

    def test_image_conversion(self):
        # Convert PNG to JPG
        out = image_converter.convert_image(self.img_path, "jpg")
        self.assertTrue(os.path.exists(out))
        self.assertTrue(out.endswith(".jpg"))

    def test_archive_conversion(self):
        # Convert ZIP to TAR
        out = archive_converter.convert_archive(self.zip_path, "tar")
        self.assertTrue(os.path.exists(out))
        self.assertTrue(out.endswith(".tar"))

    # Video/Doc tests skipped for automated run to avoid dependency heavy setup failures in this environment
    # but the code logic is present.

if __name__ == '__main__':
    unittest.main()
