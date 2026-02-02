## 2024-05-24 - Contextual Aria Labels in Lists
**Learning:** In lists of items (like a cart), generic aria-labels such as "Remove" or "Decrease quantity" are ambiguous to screen reader users navigating by controls. They need to know *which* item they are acting on.
**Action:** Always include the item name in the aria-label for actions within a list, e.g., "Remove [Item Name] from cart".
