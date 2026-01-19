## 2024-05-22 - Accessibility Inconsistency
**Learning:** While product cards have excellent accessibility (ARIA labels, keyboard support), the form components were completely missing these basics. This suggests a pattern where interactive "app-like" components got attention, but standard HTML forms were overlooked.
**Action:** When working on this codebase, prioritize auditing standard HTML elements (forms, inputs) as they are likely the weak points for accessibility.
