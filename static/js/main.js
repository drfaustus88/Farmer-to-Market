// Farmer-to-Market – Minimal vanilla JavaScript

document.addEventListener('DOMContentLoaded', function () {
    // Mobile menu toggle
    const menuBtn = document.getElementById('mobile-menu-btn');
    const mainNav = document.getElementById('main-nav');

    if (menuBtn && mainNav) {
        menuBtn.addEventListener('click', function () {
            mainNav.classList.toggle('open');
            menuBtn.classList.toggle('active');
        });
    }

    // Close mobile menu when a link is clicked
    const navLinks = document.querySelectorAll('.main-nav .nav-link, .main-nav .btn');
    navLinks.forEach(function (link) {
        link.addEventListener('click', function () {
            if (mainNav.classList.contains('open')) {
                mainNav.classList.remove('open');
                menuBtn.classList.remove('active');
            }
        });
    });
});
