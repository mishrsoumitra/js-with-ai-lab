# Activity 01: Copy or Share?

| | |
|---|---|
| Code | `01-copy-or-share.js` |
| Slides | 11 to 16 and 27 of *Just Enough JavaScript* |
| Time | about 12 minutes |
| Real code | ReactFiberHooks.js, line 3699 |

## 1. Predict
Read the code. For each letter, write what that line prints. Lines C and F print two things or a whole array, so write all of it. Then pick the line you are least sure about and say why.

## 3. Ask the AI
Focus: I want to know when JavaScript makes a second copy and when two names reach the same object.

## 4. Test the AI
### Test the rule
If the AI talks about "references", ask it for a change that shows two names reaching one object, and a change that shows a real copy. Try both.
### Check this claim
> "When you pass an array to a function, JavaScript gives the function its own copy. So a function can never change your array."

Write a small function that takes an array and calls `.push()` on it. Call it with your own array, then print your array.

## 5. Explain it back
Without the AI: when does `=` make a copy, and when does it only copy the arrow? What does `{ ...user }` copy, and what does it not copy? Write the Python twin.

## 6. Find it in React
Open: https://github.com/facebook/react/blob/v19.3.1/packages/react-reconciler/src/ReactFiberHooks.js#L3699

Question: on this line React compares two values with `is()`. If our code does `obj.x = 10` and then `setObj(obj)`, what does `is(eagerState, currentState)` give, and why? Write your answer with the line number.
