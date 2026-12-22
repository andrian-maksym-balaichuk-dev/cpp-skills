---
name: code-comments
description: "Use before writing, editing or reviewing code comments or Doxygen blocks."
---

# Code Comments

Comment only what names, types and code cannot say. Try a better name first. A comment must match current code.

Say why, not what:
- Behavior a reader would not expect: name the function and what it actually does.
- A safe repeat call, or a return value that looks wrong but is correct.
- Ownership or lifetime subtleties.
- A deliberately omitted call, and where that work happens.
- Order requirements: `Set X before Y; Y reads X`.
- A workaround, with the tool, version or bug behind it.

One line where possible, next to the dependent code; implementation notes in the implementation file. Name things, not `this` or `it`. Never restate names, a `(void)` or visible code. No module-wide patterns, plans, caller lists or remarks about readability.

Headers, if the project uses Doxygen: a block on every type and function, `/**< */` for unclear fields, `@copydoc` for contract implementations, `@throws` only for real throws.

```cpp
/**
 * @brief Executes an external process.
 *
 * @param command Command to execute.
 * @return Process execution result.
 * @throws ProcessError If execution cannot start.
 */
```
