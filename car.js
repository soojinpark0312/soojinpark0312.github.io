const stage = document.querySelector('.car');
const views = ['Front three-quarter view', 'Side view', 'Rear three-quarter view'];
let drag = null;
let index = 0;

stage.addEventListener('pointerdown', event => {
  if (!event.isPrimary || event.button !== 0 || drag) return;
  stage.setPointerCapture(event.pointerId);
  drag = {id: event.pointerId, x: event.clientX, y: event.clientY};
  stage.classList.add('dragging');
});

stage.addEventListener('pointerup', event => {
  if (drag?.id !== event.pointerId) return;
  const dx = event.clientX - drag.x;
  const dy = event.clientY - drag.y;
  if (Math.abs(dx) >= 32 && Math.abs(dx) > Math.abs(dy)) {
    index = (index - Math.sign(dx) + views.length) % views.length;
    stage.dataset.view = index;
    stage.querySelector('img').alt = views[index] + ' of a red Formula 1 car';
  }
});

stage.addEventListener('lostpointercapture', event => {
  if (event.pointerId !== drag?.id) return;
  stage.classList.remove('dragging');
  drag = null;
});
