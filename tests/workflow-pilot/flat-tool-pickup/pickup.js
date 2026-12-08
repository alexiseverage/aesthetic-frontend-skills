const pickupForm = document.querySelector('main > form')
const guide = document.querySelector('dialog')
const openGuide = document.querySelector('#open-guide')

if (new URLSearchParams(location.search).get('variant') === 'flat-2') {
  document.querySelector('#inline-guide').hidden = true
  openGuide.hidden = false
  openGuide.addEventListener('click', () => guide.showModal())
}

pickupForm.addEventListener('submit', (event) => {
  event.preventDefault()
  const time = new FormData(pickupForm).get('pickup')
  pickupForm.querySelector('[role="status"]').textContent = `Pickup reserved for ${time}.`
})
