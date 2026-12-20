// Activity 03: what && and || give back
// findOldHook is Didact's line 207-210, put inside a function.
// Each console.log line has a letter. Predict every line before you run anything.

function findOldHook(wipFiber, hookIndex) {
  return (
    wipFiber.alternate &&
    wipFiber.alternate.hooks &&
    wipFiber.alternate.hooks[hookIndex]
  )
}

const firstRender = { alternate: null }
const laterRender = { alternate: { hooks: [{ state: 3 }, { state: "hi" }] } }

console.log("A:", findOldHook(firstRender, 0))
console.log("B:", JSON.stringify(findOldHook(laterRender, 1)))
console.log("C:", findOldHook(laterRender, 5))
console.log("D:", 0 && "never")
console.log("E:", "" || null || "last")
console.log("F:", null || 2 && 3 || 4)
