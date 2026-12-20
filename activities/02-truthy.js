// Activity 02: what counts as true?
// Each console.log line has a letter. Predict every line before you run anything.

const items = []
if (items) {
  console.log("A: yes")
} else {
  console.log("A: no")
}

console.log("B:", items.length === 0)

if ("0") {
  console.log("C: yes")
} else {
  console.log("C: no")
}

if (null) {
  console.log("D: yes")
} else {
  console.log("D: no")
}

const score = 0
const shown = score || "no score"
console.log("E:", shown)

console.log("F:", Boolean(NaN), Boolean({}))
