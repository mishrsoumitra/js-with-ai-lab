// Activity 05: how React compares two values
// is() is React's own copy of Object.is, from shared/objectIs.js (types removed).
// Each console.log line has a letter. Predict every line before you run anything.

console.log("A:", Object.is(NaN, NaN), NaN === NaN)
console.log("B:", Object.is(0, -0), 0 === -0)
console.log("C:", 1 / 0, 1 / -0)

function is(x, y) {
  return (
    (x === y && (x !== 0 || 1 / x === 1 / y)) ||
    (x !== x && y !== y)
  )
}

console.log("D:", is(NaN, NaN), is(0, -0), is("a", "a"))

const v = NaN
console.log("E:", v !== v)
