## 2025-02-18 - Cart Accessibility Context
**Learning:** Cart item actions (remove, quantity) lacked context in their aria-labels, making them ambiguous for screen readers when multiple items exist.
**Action:** Always verify list-rendered interactive elements have dynamic aria-labels that include the item's unique identifier (name).
