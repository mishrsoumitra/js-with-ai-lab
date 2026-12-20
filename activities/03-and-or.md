# Activity 03: What && and || Give Back

| | |
|---|---|
| Code | `03-and-or.js` |
| Slides | 19 to 21 |
| Time | about 12 minutes |
| Real code | Didact, lines 207 to 212 |

## 1. Predict
Read the code. `findOldHook` is Didact's own line, put inside a function. For each letter, write what that line prints. Careful: `&&` and `||` do not always give back `true` or `false`.

## 3. Ask the AI
Focus: I want to know exactly what value `&&` and `||` give back, and where they stop.

## 4. Test the AI
### Test the rule
Ask the AI to give you the rule for `&&` in one sentence. Then make up two expressions of your own, predict them with the rule, and run them.
### Check this claim
> "If `wipFiber.alternate` exists but has no `hooks` key, `findOldHook` crashes with an error."

Call `findOldHook({ alternate: {} }, 0)` and print what it gives.

## 5. Explain it back
Without the AI: what does `a && b` give back, and what does `a || b` give back? Why does Didact's chain never crash on the first render? Write the Python twin.

## 6. Find it in React
Open: https://github.com/pomber/didact/blob/bb72345b2300dd4658b4736b65843e05dac39643/didact.js#L207

Question: on the very first render, what is `oldHook`? Which line of Didact uses `oldHook` next, and what does that line do with it? Write your answer with the line number.
