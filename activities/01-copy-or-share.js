// Activity 01: copy or share?
// Each console.log line has a letter. Predict every line before you run anything.

const a = { count: 1 }
const b = a
b.count = 2
console.log("A:", a.count)

let x = 1
let y = x
y = 2
console.log("B:", x)

const list = [1, 2]
const other = list
other.push(3)
console.log("C:", JSON.stringify(list))

const user = { name: "Asha", marks: { maths: 90 } }
const copy = { ...user }
copy.name = "Ravi"
copy.marks.maths = 50
console.log("D:", user.name)
console.log("E:", user.marks.maths)
console.log("F:", copy === user, copy.marks === user.marks)
