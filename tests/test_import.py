import unittest


class ImportTests(unittest.TestCase):
    def test_package_and_testing_import(self):
        import maria_cacau_module
        import maria_cacau_module.testing

        self.assertTrue(maria_cacau_module.__doc__)


if __name__ == "__main__":
    unittest.main()
