// Activity 08: React's circular list of updates
// enqueue() is React's code from ReactFiberConcurrentUpdates.js, lines 69-77,
// put inside a function. The do-while at the end is how React reads the list.
// Each console.log line has a letter. Predict every line before you run anything.

function enqueue(queue, update) {
  const pending = queue.pending
  if (pending === null) {
    update.next = update
  } else {
    update.next = pending.next
    pending.next = update
  }
  queue.pending = update
}

const queue = { pending: null }
const u1 = { name: "u1" }
const u2 = { name: "u2" }
const u3 = { name: "u3" }

enqueue(queue, u1)
console.log("A:", queue.pending.next.name)

enqueue(queue, u2)
enqueue(queue, u3)
console.log("B:", queue.pending.name)
console.log("C:", queue.pending.next.name)
console.log("D:", u1.next.name, u2.next.name, u3.next.name)

const seen = []
const first = queue.pending.next
let update = first
do {
  seen.push(update.name)
  update = update.next
} while (update !== null && update !== first)
console.log("E:", seen.join(" "))
