# Activity 08: React's Circular List of Updates

| | |
|---|---|
| Code | `08-circular-queue.js` |
| Slides | 55 to 59 |
| Time | about 15 minutes |
| Real code | ReactFiberConcurrentUpdates.js, lines 69 to 77, and ReactFiberHooks.js, line 1372 |

## 1. Predict
Read the code. `enqueue` is React's own code, put inside a function. Draw boxes and arrows on paper for u1, u2 and u3 before you write your answers. For each letter, write what that line prints.

## 3. Ask the AI
Focus: I want to know why React keeps only one arrow, `queue.pending`, and how it still reaches both the oldest and the newest update.

## 4. Test the AI
### Test the rule
Add a fourth update, u4. Predict B, C and D again with your drawing, then run it.
### Check this claim
> "You can change the `do { ... } while (...)` at the end into a normal `while (...) { ... }` with the same condition, and it still visits all three updates."

Make that change in your copy and print what `seen` holds.

## 5. Explain it back
Without the AI: in React's circular list, which update does `queue.pending` point at, and which one is `queue.pending.next`? Why does React's loop need a do-while?

## 6. Find it in React
Open: https://github.com/facebook/react/blob/v19.3.1/packages/react-reconciler/src/ReactFiberHooks.js#L1372

Question: is `baseQueue.next` the oldest update or the newest one? Which line of ReactFiberConcurrentUpdates.js made it that way? Write your answer with the line numbers.
