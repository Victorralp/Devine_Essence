## 2026-01-31 - [Added accessible feedback to cart actions]
**Learning:** Adding items to cart is a critical action that often lacks screen reader feedback. Simply updating a number in the header is invisible to non-sighted users. Using `aria-live="polite"` with a status message provides immediate confirmation.
**Action:** Always pair visual feedback (like toasts or button state changes) with an `aria-live` region for screen readers. Ensure `aria-live` regions are present in the DOM before content updates.
