import unittest
from etl_pipeline import transform


class TestSkuTransformation(unittest.TestCase):
    def test_item_sku_transformation(self):
        result = transform({"id": 1, "sku_id": 1}, "items")

        self.assertEqual(result["sku_id"], "SPTBG-1")
        self.assertIsInstance(result["sku_id"], str)

    def test_order_sku_transformation(self):
        result = transform({"id": 101, "sku_id": 74}, "orders")

        self.assertEqual(result["sku_id"], "SPTBG-74")
        self.assertIsInstance(result["sku_id"], str)

    def test_missing_sku_id(self):
        with self.assertRaises(ValueError):
            transform({"id": 9}, "items")


if __name__ == "__main__":
    unittest.main()
