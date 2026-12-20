// Activity 06: functions that remember
// makeHook is a small version of Didact's useState (lines 206-234).
// Each console.log line has a letter. Predict every line before you run anything.

function makeCounter() {
  let count = 0
  return () => {
    count += 1
    return count
  }
}

const a = makeCounter()
const b = makeCounter()
a()
a()
console.log("A:", a())
console.log("B:", b())

function makeHook(initial) {
  const hook = { state: initial, queue: [] }
  const setState = action => hook.queue.push(action)
  return [hook, setState]
}

const [hook1, set1] = makeHook(0)
const [hook2, set2] = makeHook(10)
set1(c => c + 1)
set1(c => c + 1)
set2(c => c * 2)
console.log("C:", hook1.queue.length, hook2.queue.length)

let state = hook1.state
for (const action of hook1.queue) {
  state = action(state)
}
console.log("D:", state)
