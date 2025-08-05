// Smooth fade-in on load
window.addEventListener('DOMContentLoaded', () => {
  document.body.style.opacity = 0;
  setTimeout(() => {
    document.body.style.transition = 'opacity 0.8s';
    document.body.style.opacity = 1;
  }, 100);

  // Button navigation
  document.getElementById('loginBtn').onclick = () => {
    window.location.href = 'login.html';
  };
  document.getElementById('registerBtn').onclick = () => {
    window.location.href = 'register.html';
  };
});