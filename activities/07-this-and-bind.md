# Activity 07: This and Bind

| | |
|---|---|
| Code | `07-this-and-bind.js` |
| Slides | 39 to 43 |
| Time | about 12 minutes |
| Real code | ReactFiberHooks.js, lines 1953 to 1957 and 3626 |

## 1. Predict
Read the code. `dispatch` is a small version of React's `dispatchSetState`. For each letter, write what that line prints.

## 3. Ask the AI
Focus: I want to know what `bind` fills in, and what `null` means as the first input to `bind`.

## 4. Test the AI
### Test the rule
Ask the AI to rewrite `setCount` without `bind`, using an arrow function. Replace it in your copy and check that D and E print the same.
### Check this claim
> "If you copy a method into a variable, like `const f = user.sayHi`, it still remembers its object, just like in Python."

Do exactly that, call `f()`, and print what it gives.

## 5. Explain it back
Without the AI: what is `this` inside a method? What does `bind` fill in, and in what order? Why does React pass `null` first?

## 6. Find it in React
Open: https://github.com/facebook/react/blob/v19.3.1/packages/react-reconciler/src/ReactFiberHooks.js#L1953

Question: `dispatchSetState` (line 3626) takes three inputs. Which two does `bind` fill on lines 1953 to 1957, and which one is left for our click? Write your answer with the line numbers.
