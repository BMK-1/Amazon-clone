class Order:
    def __init__(self, order_id, user_id, product_ids, total_amount):
        self.order_id = order_id
        self.user_id = user_id
        self.product_ids = product_ids
        self.total_amount = total_amount

    def __repr__(self):
        return f"Order(order_id={self.order_id}, user_id={self.user_id}, total_amount={self.total_amount})"

    def calculate_total(self, product_prices):
        self.total_amount = sum(product_prices[product_id] for product_id in self.product_ids)
        return self.total_amount

    def add_product(self, product_id):
        if product_id not in self.product_ids:
            self.product_ids.append(product_id)

    def remove_product(self, product_id):
        if product_id in self.product_ids:
            self.product_ids.remove(product_id)