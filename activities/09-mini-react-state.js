// Activity 09: a toy version of what React does when you call setCount.
// Every part comes from the earlier activities. The real code is in:
//   ReactFiberHooks.js   mountState (line 1948), dispatchSetState (line 3626),
//                        the Object.is check (line 3699), the do-while reader (lines 1372-1544)
//   ReactFiberConcurrentUpdates.js   the circular list (lines 69-77)
// It is a toy: real React renders later and keeps more bookkeeping.
// Each console.log line has a letter. Predict every line before you run anything.

const is = Object.is

function basicStateReducer(state, action) {
  return typeof action === "function" ? action(state) : action
}

const fiber = { hook: null, renders: 0, skipped: 0 }

function mountState(initialState) {
  const queue = { pending: null }
  fiber.hook = { memoizedState: initialState, queue }
  const dispatch = dispatchSetState.bind(null, fiber, queue)
  return [initialState, dispatch]
}

function dispatchSetState(fiber, queue, action) {
  const update = { action, next: null }
  // React checks early only when nothing else is waiting (real React checks the fiber's lanes)
  if (queue.pending === null) {
    const eagerState = basicStateReducer(fiber.hook.memoizedState, action)
    if (is(eagerState, fiber.hook.memoizedState)) {
      fiber.skipped += 1
      return
    }
  }
  const pending = queue.pending
  if (pending === null) {
    update.next = update
  } else {
    update.next = pending.next
    pending.next = update
  }
  queue.pending = update
}

function render() {
  const hook = fiber.hook
  if (hook.queue.pending === null) {
    return hook.memoizedState          // nothing waiting, so no render
  }
  const first = hook.queue.pending.next
  let newState = hook.memoizedState
  let update = first
  do {
    newState = basicStateReducer(newState, update.action)
    update = update.next
  } while (update !== null && update !== first)
  hook.queue.pending = null
  hook.memoizedState = newState
  fiber.renders += 1
  return newState
}

const [count, setCount] = mountState(0)

setCount(c => c + 1)
setCount(c => c + 1)
setCount(5)
console.log("A:", render())

setCount(c => c)
console.log("B:", fiber.skipped, fiber.renders)

setCount(count + 1)
console.log("C:", render())
