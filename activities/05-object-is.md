# Activity 05: How React Compares Two Values

| | |
|---|---|
| Code | `05-object-is.js` |
| Slides | 25 to 27 |
| Time | about 12 minutes |
| Real code | shared/objectIs.js and ReactFiberHooks.js, line 113 |

## 1. Predict
Read the code. `is()` is React's own copy of `Object.is`. For each letter, write what that line prints. Line C uses division by zero, which JavaScript allows.

## 3. Ask the AI
Focus: I want to understand each half of React's `is()` function: what the first half checks, and what `x !== x` checks.

## 4. Test the AI
### Test the rule
Ask the AI which values make `x !== x` true. Test its answer with at least five different values.
### Check this claim
> "`is(x, y)` and `x === y` give different answers only when NaN is involved, or when 0 and -0 are compared."

This claim may be true or false. Write a loop that tries every pair from a list of values, such as `[NaN, 0, -0, 1, "a", "", null, undefined, true, {}]`, and prints the pairs where the two answers differ.

## 5. Explain it back
Without the AI: what does the first half of the `return` line check, and why does it need `1 / x === 1 / y`? What does the second half check? Why does React need this function at all?

## 6. Find it in React
Open: https://github.com/facebook/react/blob/v19.3.1/packages/react-reconciler/src/ReactFiberHooks.js#L113

Question: what name does ReactFiberHooks.js give to this function when it imports it, and on which line? Write your answer with the line number.
