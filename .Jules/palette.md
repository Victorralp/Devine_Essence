## 2024-05-22 - Cart Accessibility Pattern
**Learning:** Generic ARIA labels in lists (e.g., "Remove item") are insufficient for screen readers. Users need context (e.g., "Remove Herbal Soap"). Also, visual-only feedback for state changes leaves screen reader users in the dark.
**Action:** Use dynamic `aria-label` including item name. Implement a shared live region (`role="status"`) for immediate feedback on state changes (quantity updates, removal).
