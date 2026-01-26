## 2024-05-22 - Contextual ARIA Labels for Repeated Actions
**Learning:** In lists of items (like a shopping cart), generic buttons like "Remove" or "Increase quantity" are confusing for screen reader users because they don't know *which* item is being affected.
**Action:** Always include the item name in the `aria-label`, e.g., "Remove Herbal Soap from cart" instead of just "Remove item".
