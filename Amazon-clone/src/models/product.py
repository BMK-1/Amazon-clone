class Product:
    def __init__(self, id, name, description, price, stock):
        self.id = id
        self.name = name
        self.description = description
        self.price = price
        self.stock = stock

    def is_in_stock(self):
        return self.stock > 0

    def reduce_stock(self, quantity):
        if quantity <= self.stock:
            self.stock -= quantity
            return True
        return False

    def __repr__(self):
        return f"<Product {self.name} (ID: {self.id})>"