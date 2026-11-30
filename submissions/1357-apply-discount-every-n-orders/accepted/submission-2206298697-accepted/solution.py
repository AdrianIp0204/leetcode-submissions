class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.curr = 0
        self.discount = 1 - discount/100
        self.data = {product:price for product, price in zip(products, prices)}

    def getBill(self, products: list[int], amounts: list[int]) -> float:
        bill = 0
        self.curr += 1
        for product, amount in zip(products, amounts):
            bill += self.data[product] * amount
        if self.curr == self.n:
            self.curr = 0
            return bill * self.discount
        return bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
