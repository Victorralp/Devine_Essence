## 2024-05-22 - [Hidden Code Duplication]
**Learning:** Discovered that `Cart` page implements cart items inline instead of using the existing `CartItem` component. This led to confusion when applying ARIA labels. Always verify which component is actually rendering in the DOM.
**Action:** When modifying components, use `grep` or inspect the DOM structure carefully to verify usage before assuming the component is live.
