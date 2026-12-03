import unittest
import database
import os

class TestDatabase(unittest.TestCase):

    def setUp(self):
        self.original_database = database.DATABASE_NAME
        self.test_database = "test_mini_erp.db"

        if os.path.exists(self.test_database):
            os.remove(self.test_database)

        database.set_database_name(self.test_database)

        initialized = database.initialize_database()
        self.assertTrue(initialized)

    def test_add_product(self):
        result = database.add_product("Keyboard", 50, 10)
        self.assertEqual(True, result)

        products, success = database.get_products()
        self.assertEqual(True, success)
        self.assertEqual(1, len(products))

    def test_add_product_negative_price(self):
        result = database.add_product("Mouse", -20, 5)
        self.assertEqual(False, result)

        products, success = database.get_products()
        self.assertEqual(True, success)
        self.assertEqual(0, len(products))

    def test_add_product_negative_stock(self):
        result = database.add_product("Mouse", 25, -5)
        self.assertFalse(result)

        products, success = database.get_products()
        self.assertTrue(success)
        self.assertEqual(0, len(products))

    def test_get_product_by_id(self):
        database.add_product("Monitor", 150, 5)

        product, success = database.get_product_by_id(1)
        self.assertEqual(True, success)
        self.assertEqual("Monitor", product[1])
        self.assertEqual(150.0, product[2])

    def test_get_product_by_id_not_found(self):
        product, success = database.get_product_by_id(999)
        self.assertEqual(True, success)
        self.assertEqual(None, product)

    def test_update_product(self):
        database.add_product("Keyboard", 50, 10)

        updated, success = database.update_product(1, 60, 20)
        self.assertEqual(True, success)
        self.assertEqual(True, updated)

        product, success = database.get_product_by_id(1)
        self.assertEqual(True, success)
        self.assertEqual(60.0, product[2])
        self.assertEqual(20, product[3])

    def test_update_product_not_found(self):
        updated, success = database.update_product(999, 60, 20)
        self.assertEqual(True, success)
        self.assertEqual(False, updated)

    def test_delete_product(self):
        database.add_product("Mouse", 25, 5)
        deleted, success = database.delete_product(1)
        self.assertEqual(True, success)
        self.assertEqual(True, deleted)

        product, success = database.get_product_by_id(1)
        self.assertEqual(True, success)
        self.assertEqual(None, product)

    def test_delete_product_not_found(self):
        deleted, success = database.delete_product(999)
        self.assertEqual(True, success)
        self.assertEqual(False, deleted)

    def test_search_product(self):
        database.add_product("Gaming Keyboard", 80, 5)
        database.add_product("Gaming Mouse", 40, 10)

        found, success = database.search_product("Gaming")
        self.assertEqual(True, success)
        self.assertEqual(2, len(found))
        self.assertEqual("Gaming Keyboard", found[0][1])
        self.assertEqual("Gaming Mouse", found[1][1])

    def test_get_low_stock_products(self):
        database.add_product("Gaming Keyboard", 80, 3)
        database.add_product("Gaming Mouse", 40, 5)
        database.add_product("Mouse", 25, 10)

        products, success = database.get_low_stock_products()
        self.assertEqual(True, success)
        self.assertEqual(2, len(products))
        self.assertEqual("Gaming Keyboard", products[0][1])
        self.assertEqual("Gaming Mouse", products[1][1])

    def test_get_low_stock_products_empty(self):
        database.add_product("Gaming Keyboard", 80, 20)

        products, success = database.get_low_stock_products()
        self.assertEqual(True, success)
        self.assertEqual(0, len(products))

    def test_add_product_zero_values(self):
        result = database.add_product("Free Sample", 0, 0)
        self.assertEqual(True, result)

        products, success = database.get_products()
        self.assertEqual(True, success)
        self.assertEqual(1, len(products))
        
    def tearDown(self):
        database.set_database_name(self.original_database)
        if os.path.exists("test_mini_erp.db"):
            os.remove("test_mini_erp.db")

if __name__ == "__main__":
    unittest.main()