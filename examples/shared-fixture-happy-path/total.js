export function orderTotal(order) {
  if (!order.items.length) throw new Error('order has no items');
  return order.items.reduce((sum, item) => sum + item.price * item.qty, 0);
}
