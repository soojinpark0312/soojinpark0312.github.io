const button = document.querySelector('header button');
const navigation = document.querySelector('nav');
button.hidden = false;

function setMenu(open) {
  button.setAttribute('aria-expanded', String(open));
  button.textContent = open ? 'Close ×' : 'Menu';
  navigation.classList.toggle('open', open);
}

button.addEventListener('click', () => setMenu(!navigation.classList.contains('open')));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && navigation.classList.contains('open')) {
    setMenu(false);
    button.focus();
  }
});
