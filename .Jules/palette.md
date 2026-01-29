## 2025-05-18 - Missing Accessibility Utilities
**Learning:** The project lacked standard accessibility utility classes (like `.sr-only`), making it difficult to implement invisible screen reader feedback without adding custom styles repeatedly.
**Action:** Added `.sr-only` to `src/App.css` to serve as a global utility. Future accessibility tasks can rely on this being present.

## 2025-05-18 - Double-Add Bug in Modal Pattern
**Learning:** The `ProductModal` component handles adding to cart internally, but also accepts an `onAddToCart` callback. A pattern emerged where the parent component (`ProductCard`) was redundantly calling `addToCart` in this callback, resulting in items being added twice.
**Action:** When using `ProductModal` or similar components with internal logic, verify if callbacks are for *notification* only or if they are expected to perform the action.
