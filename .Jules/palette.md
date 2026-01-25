## 2024-05-23 - Cart Quantity & Accessibility
**Learning:** The `addToCart` function in `CartContext` only added single items, but the UI allowed selecting quantity > 1. This disconnect caused user frustration (adding 5 items resulted in only 1 added). Also, icon-only buttons in the cart lacked accessible names.
**Action:** When reviewing e-commerce quantity selectors, verify the state management supports batch additions. Always ensure icon-only buttons have `aria-label` and `title` for accessibility.
