# https://leetcode.com/problems/apply-discount-every-n-orders/


class Cashier:
    """1357. Apply Discount Every n Orders

    There is a supermarket that is frequented by many customers. The products
    sold at the supermarket are represented as two parallel integer arrays
    products and prices, where the ith product has an ID of products[i] and a
    price of prices[i].

    When a customer is paying, their bill is represented as two parallel
    integer arrays product and amount, where the jth product they purchased
    has an ID of product[j], and amount[j] is how much of the product they
    bought. Their subtotal is calculated as the sum of each amount[j] * (price
    of the jth product).

    The supermarket decided to have a sale. Every nth customer paying for their
    groceries will be given a percentage discount. The discount amount is
    given by discount, where they will be given discount percent off their
    subtotal. More formally, if their subtotal is bill, then they would
    actually pay bill * ((100 - discount) / 100).

    Implement the Cashier class:

    Cashier(int n, int discount, int[] products, int[] prices) Initializes the
    object with n, the discount, and the products and their prices.

    double getBill(int[] product, int[] amount) Returns the final total of the
    bill with the discount applied (if any). Answers within 10-5 of the actual
    value will be accepted.
    """

    def __init__(
        self, n: int, discount: int, products: list[int], prices: list[int]
    ) -> None:
        # Store n and discount for later use
        self.n = n
        self.discount = discount
        # Build product-to-price map for O(1) lookups
        self.price_map = {prod: price for prod, price in zip(products, prices)}
        # Track how many customers have paid so far
        self.customer_count = 0

    def get_bill(self, product: list[int], amount: list[int]) -> float:
        # Advance the customer counter
        self.customer_count += 1
        # Compute raw subtotal from price * quantity
        subtotal = 0.0
        for prod, qty in zip(product, amount):
            subtotal += self.price_map[prod] * qty
        # Apply discount only on every nth customer
        if self.customer_count % self.n == 0:
            subtotal *= (100 - self.discount) / 100.0
        return subtotal

    getBill = get_bill
