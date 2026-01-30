## 2024-05-21 - Contextual ARIA Labels in Lists
**Learning:** In list views like shopping carts, generic action buttons (like "Remove" or "Decrease") fail to provide context to screen reader users, making it unclear *which* item is being modified.
**Action:** Always interpolate the item's name into the `aria-label` for repetitive actions (e.g., `aria-label={"Remove ${item.name} from cart"}`) to ensure clarity and confidence.
