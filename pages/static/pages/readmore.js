document.addEventListener('DOMContentLoaded', function () {
  const btn = document.getElementById('read-toggle');
  if (!btn) return;

  const shortEl = document.getElementById('short');
  const fullEl = document.getElementById('full');

  let expanded = false;

  btn.addEventListener('click', function (e) {
    e.preventDefault();
    expanded = !expanded;
    if (expanded) {
      shortEl.style.display = 'none';
      fullEl.style.display = 'inline';
      btn.textContent = 'Show less';
    } else {
      shortEl.style.display = 'inline';
      fullEl.style.display = 'none';
      btn.textContent = 'Read more';
    }
  });
});
