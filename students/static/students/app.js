document.addEventListener('DOMContentLoaded', function () {
  const form = document.querySelector('[data-confirm-delete]');
  if (form) form.addEventListener('submit', function (event) {
    if (!window.confirm('Are you sure you want to delete this student?')) event.preventDefault();
  });
});
