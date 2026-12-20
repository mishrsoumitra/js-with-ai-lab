# Activity 06: Functions That Remember

| | |
|---|---|
| Code | `06-closures.js` |
| Slides | 34 to 38 |
| Time | about 15 minutes |
| Real code | Didact, lines 206 to 234 |

## 1. Predict
Read the code. `makeHook` is a small version of Didact's `useState`. For each letter, write what that line prints. Count the calls to `a()` carefully.

## 3. Ask the AI
Focus: I want to know where `count` and `hook` live after their function has finished, and how the inner function finds them.

## 4. Test the AI
### Test the rule
Ask the AI to explain line D step by step. Then add a third `set1(...)` call of your own, predict line D again, and run it.
### Check this claim
> "A closure copies the value of a variable at the moment the inner function is made. So if the variable changes later, the inner function still sees the old value."

Make `let n = 1`, then `const show = () => n`, then change `n` to 5, and print `show()`.

## 5. Explain it back
Without the AI: why does `a()` keep counting after `makeCounter` has finished? Why do `set1` and `set2` never mix their queues? How does Python's `nonlocal` fit in?

## 6. Find it in React
Open: https://github.com/pomber/didact/blob/bb72345b2300dd4658b4736b65843e05dac39643/didact.js#L221

Question: Didact's `setState` uses a variable that lives in `useState`'s box. Which variable is it, and on which line does `setState` push into it? Write your answer with the line number.
