STANDARD_GST = 0.18
LOYALTY_DISCOUNT = 0.10


def apply_discount(price: float, is_member: bool = False) -> float:
  discount = 0.0
  if is_member:
    discount = price * LOYALTY_DISCOUNT
  return price - discount


def calculate_final_price(
    price: float, is_member: bool = False, custom_gst: float | None = None
) -> tuple[float, float]:
  discounted_price = apply_discount(price, is_member)
  if custom_gst is None:
    active_gst = STANDARD_GST
  else:
    active_gst = custom_gst
  tax_amount = discounted_price * active_gst
  final_total = discounted_price + tax_amount
  return (round(discounted_price, 2), round(final_total, 2))


disc1, total1 = calculate_final_price(1000, False)
print(f"Customer 1 -> After Discount: Rs {disc1} | Final Total: Rs {total1}")

disc2, total2 = calculate_final_price(1000, True)
print(f"Customer 2 -> After Discount: Rs {disc2} | Final Total: Rs {total2}")

disc3, total3 = calculate_final_price(2000, True, custom_gst=0.05)
print(f"Customer 3 -> After Discount: Rs {disc3} | Final Total: Rs {total3}")

print(f"Global STANDARD_GST intact: {STANDARD_GST}")