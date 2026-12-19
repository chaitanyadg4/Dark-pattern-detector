
from scorer import ComplianceScorer


print("\n===================================")
print("       DRIP PRICING TEST")
print("===================================")


scorer = ComplianceScorer()


# Listed product price
listed_price = 2499


# Additional charges
shipping_fee = 50

handling_fee = 99

insurance_fee = 199

hidden_service_fee = 299


# Calculate final price
final_total = (
    listed_price
    + shipping_fee
    + handling_fee
    + insurance_fee
    + hidden_service_fee
)


# Calculate drip pricing percentage
delta = scorer.calculate_drip_pricing(
    listed_price,
    final_total
)


print("\nListed Product Price: ₹", listed_price)

print("Shipping Fee: ₹", shipping_fee)

print("Handling Fee: ₹", handling_fee)

print("Insurance Fee: ₹", insurance_fee)

print("Hidden Service Fee: ₹", hidden_service_fee)

print("\nFinal Checkout Price: ₹", final_total)

print("\nDrip Pricing Delta:", delta, "%")


print("\n========== TEST COMPLETED ==========")
