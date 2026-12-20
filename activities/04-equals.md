# Activity 04: Two Kinds of Equals

| | |
|---|---|
| Code | `04-equals.js` |
| Slides | 23 and 24 |
| Time | about 10 minutes |
| Real code | ReactFiberHooks.js, line 839 |

## 1. Predict
Read the code. For each letter, write what that line prints. Remember that Python's `==` never changes the type of a value. JavaScript's `==` is different.

## 3. Ask the AI
Focus: I want to know what `==` does before it compares, and why people say to use `===`.

## 4. Test the AI
### Test the rule
Ask the AI what `==` turns each side into before comparing. Use that to predict `"5" == 5` and `true == 1`, then run them.
### Check this claim
> "`x != null` is a short way to write `x !== null && x !== undefined`."

This claim may be true or false. Test it with at least six different values of `x`, including `0`, `""` and `false`, and compare the two sides for each.

## 5. Explain it back
Without the AI: what is the difference between `==` and `===`? What is special about `null == undefined`? What does `x != null` check?

## 6. Find it in React
Open: https://github.com/facebook/react/blob/v19.3.1/packages/react-reconciler/src/ReactFiberHooks.js#L839

Question: React's rules say to always use `===`, but this line uses `!= null`. Which two values does this one check catch? Write your answer with the line number.
