import unittest

from main import check_documents


class TestCheckDocuments(unittest.TestCase):
    def test_matching_documents(self):
        invoice = {"buyer": "ABC Ltd", "quantity": 500, "unit_price": 25, "total": 12500}
        packing_list = {"buyer": "ABC LTD.", "quantity": 500}
        self.assertEqual(check_documents(invoice, packing_list), [])

    def test_finds_all_errors(self):
        invoice = {"buyer": "ABC Ltd", "quantity": 500, "unit_price": 25, "total": 13000}
        packing_list = {"buyer": "XYZ Ltd", "quantity": 450}
        self.assertEqual(len(check_documents(invoice, packing_list)), 3)


if __name__ == "__main__":
    unittest.main()
