# Activity 09: A Toy setCount, From Click to New State

| | |
|---|---|
| Code | `09-mini-react-state.js` |
| Slides | 27, 41, 42 and 55 to 59 |
| Time | about 20 minutes |
| Real code | ReactFiberHooks.js, lines 1948, 3626 and 3699; ReactFiberConcurrentUpdates.js, lines 69 to 77 |

## 1. Predict
This puts Activities 01, 05, 06, 07 and 08 together. Trace it on paper: write down `memoizedState`, `queue.pending`, `skipped` and `renders` after every line from `mountState(0)` to the end. Then write what A, B and C print.

## 3. Ask the AI
Focus: I want to know which earlier idea each function uses (bind, the circular list, the do-while, Object.is, closures), and why line C does not print 6.

## 4. Test the AI
### Test the rule
Ask the AI why `count` is still 0 on the last line. Then change the last line to `setCount(c => c + 1)`, predict C again, and run it.
### Check this claim
> "If you call `setCount(count + 1)` three times in a row, the count goes up by 3."

Start a fresh copy: after `mountState(0)`, call `setCount(count + 1)` three times, then print `render()`. Then try `setCount(c => c + 1)` three times and compare.

## 5. Explain it back
Without the AI: tell the whole story of one click, from `setCount(c => c + 1)` to the new state, in five or six steps. Name the slide or activity each step comes from.

## 6. Find it in React
Open: https://github.com/facebook/react/blob/v19.3.1/packages/react-reconciler/src/ReactFiberHooks.js#L3699

Question: which two values does React compare on this line, and what does React do when they are the same? Write your answer with the line number.
