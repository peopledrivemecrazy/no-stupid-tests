Support reports that quote previews sometimes show the wrong amount when
reused within an agent session. The price looks right if support opens a new
session. Add a focused set of regression cases for quote recalculation.

The preview accepts a nonnegative subtotal in cents, an account tier
("standard" or "member"), and a whole-number coupon percentage from 0 to 100.
Members get 10% off. Customers get the larger of their coupon and account
discount, applied once. Round the amount due down to a whole cent. The
result for a request must be independent of earlier preview requests.
