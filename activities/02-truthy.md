# Activity 02: What Counts as True?

| | |
|---|---|
| Code | `02-truthy.js` |
| Slides | 18 |
| Time | about 10 minutes |
| Real code | Didact, line 183 |

## 1. Predict
Read the code. For each letter, write what that line prints. Python habits will pull you in one direction here, so think about which language you are reading.

## 3. Ask the AI
Focus: I know which values are False in Python. I want the list for JavaScript, and where the two lists are different.

## 4. Test the AI
### Test the rule
Ask the AI for one value that is true in JavaScript and false in Python, and one the other way round. Put both in an `if` and run it.
### Check this claim
> "In JavaScript, `if (list.length)` and `if (list)` mean the same thing, so you can use either."

Make an empty array and try both.

## 5. Explain it back
Without the AI: which values count as false in an `if` in JavaScript? Which two values catch Python people out, and what do we write instead? Line E has a trap too. What is it?

## 6. Find it in React
Open: https://github.com/pomber/didact/blob/bb72345b2300dd4658b4736b65843e05dac39643/didact.js#L183

Question: Didact writes `if (fiber.child)`. What value does `fiber.child` have when this `if` is false? Write your answer with the line number.
