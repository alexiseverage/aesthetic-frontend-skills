const addButtons = [...document.querySelectorAll("[data-add]")]
const names = new Map(addButtons.map(button => [button.dataset.add, button.textContent]))
const stack = document.querySelector("#stack")
const items = document.querySelector("#items")
const count = document.querySelector("#count")
const empty = document.querySelector("#empty")
const make = document.querySelector("#make")
const offer = document.querySelector("#offer")
const status = document.querySelector("#status")
const selection = []

function render() {
  stack.replaceChildren()
  items.replaceChildren()
  empty.hidden = selection.length !== 0
  make.disabled = selection.length === 0
  count.textContent = selection.length + " of 3 charms"
  offer.hidden = true
  for (const button of addButtons) {
    const selected = selection.includes(button.dataset.add)
    button.setAttribute("aria-disabled", String(selected))
    button.textContent = names.get(button.dataset.add) + (selected ? " ✓ Added" : "")
  }
  for (const [position, id] of selection.entries()) {
    const charm = document.createElement("i")
    charm.className = "token " + id
    stack.append(charm)

    const row = document.createElement("li")
    const name = document.createElement("strong")
    name.textContent = names.get(id)
    const actions = document.createElement("div")
    actions.className = "actions"

    const move = action("Move earlier", "Move " + names.get(id) + " earlier", () => {
      if (position === 0) return
      const previous = selection[position - 1]
      selection[position - 1] = id
      selection[position] = previous
      render()
      items.children[position - 1].querySelector("button").focus()
      status.textContent = names.get(id) + " moved to position " + position + "."
    })
    move.setAttribute("aria-disabled", String(position === 0))

    const remove = action("Remove", "Remove " + names.get(id), () => {
      selection.splice(position, 1)
      render()
      addButtons.find(button => button.dataset.add === id).focus()
      status.textContent = names.get(id) + " removed."
    })
    actions.append(move, remove)
    row.append(name, actions)
    items.append(row)
  }
}

function action(label, accessibleName, callback) {
  const button = document.createElement("button")
  button.textContent = label
  button.setAttribute("aria-label", accessibleName)
  button.addEventListener("click", callback)
  return button
}

for (const button of addButtons) {
  button.addEventListener("click", () => {
    if (selection.includes(button.dataset.add)) return
    selection.push(button.dataset.add)
    render()
    status.textContent = names.get(button.dataset.add) + " added. " + count.textContent + "."
  })
}

make.addEventListener("click", () => {
  const message = selection.map(id => names.get(id)).join(" → ")
  offer.querySelector("p").textContent = message
  offer.hidden = false
  status.textContent = "Offer ready. " + message
})
render()
