## 2024-05-22 - [Live Region Feedback]
**Learning:** Adding visual-only feedback (like button class changes) leaves screen reader users in the dark. A simple local `aria-live` region is a lightweight solution for component-specific actions.
**Action:** Always pair visual feedback animations with a status update in an `aria-live` region.

## 2024-05-22 - [Component Duplication]
**Learning:** UX improvements to shared components (like ProductCard) fail if pages inline the logic instead of using the component.
**Action:** Audit pages for duplicated component logic before assuming a fix is global.
