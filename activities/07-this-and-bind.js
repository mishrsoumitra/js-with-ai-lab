// Activity 07: this and bind
// dispatch() is a small version of React's dispatchSetState(fiber, queue, action).
// Each console.log line has a letter. Predict every line before you run anything.

const user = {
  firstName: "Asha",
  sayHi() {
    return "Hi, " + this.firstName
  },
}
console.log("A:", user.sayHi())

const g = user.sayHi.bind(user)
console.log("B:", g())

function mul(a, b) {
  return a * b
}
const triple = mul.bind(null, 3)
console.log("C:", triple(4))

function dispatch(fiber, queue, action) {
  queue.push(fiber + ":" + action)
  return queue.length
}

const queue = []
const setCount = dispatch.bind(null, "Counter", queue)
setCount("+1")
console.log("D:", setCount("+1"))
console.log("E:", JSON.stringify(queue))
