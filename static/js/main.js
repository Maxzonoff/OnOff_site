/**
 * Основные скрипты OnOff.
 *
 * Навигация, анимации, AJAX запросы.
 */

document.addEventListener('DOMContentLoaded', function() {

    // === Навигация при скролле ===
    const navbar = document.getElementById('mainNav');

    function updateNavbar() {
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    }

    window.addEventListener('scroll', updateNavbar);
    updateNavbar();

    // === Кнопка наверх ===
    const scrollTop = document.getElementById('scrollTop');

    window.addEventListener('scroll', function() {
        if (window.scrollY > 500) {
            scrollTop.classList.add('visible');
        } else {
            scrollTop.classList.remove('visible');
        }
    });

    scrollTop.addEventListener('click', function() {
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    });

    // === Плавная прокрутка для якорных ссылок ===
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // === Анимация при скролле (Intersection Observer) ===
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in-up');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    document.querySelectorAll('.advantage-card, .service-card, .handler-card, .review-card').forEach(el => {
        observer.observe(el);
    });

    // === Вспомогательные функции ===

    /**
     * Получает значение cookie по имени.
     * @param {string} name - Имя cookie
     * @returns {string|null} Значение cookie
     */
    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }

    /**
     * Показывает сообщение об ошибке.
     * @param {string} message - Текст ошибки
     */
    function showError(message) {
        alert(message); // Можно заменить на кастомный toast
    }

    // === Маска для телефона ===
    const phoneInputs = document.querySelectorAll('input[type="tel"]');

    phoneInputs.forEach(input => {
        input.addEventListener('input', function(e) {
            let value = e.target.value.replace(/\D/g, '');
            if (value.length > 0) {
                if (value[0] === '7' || value[0] === '8') {
                    value = value.substring(1);
                }
                let formattedValue = '+7';
                if (value.length > 0) {
                    formattedValue += ' (' + value.substring(0, 3);
                }
                if (value.length >= 3) {
                    formattedValue += ') ' + value.substring(3, 6);
                }
                if (value.length >= 6) {
                    formattedValue += '-' + value.substring(6, 8);
                }
                if (value.length >= 8) {
                    formattedValue += '-' + value.substring(8, 10);
                }
                e.target.value = formattedValue;
            }
        });
    });

    // === Ленивая загрузка изображений ===
    const lazyImages = document.querySelectorAll('img[data-src]');

    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.removeAttribute('data-src');
                observer.unobserve(img);
            }
        });
    });

    lazyImages.forEach(img => imageObserver.observe(img));

    // === Виджет обратного звонка ===
    (function() {
        const callbackBtn = document.getElementById('callbackBtn');
        const callbackClose = document.getElementById('callbackClose');
        const callbackForm = document.getElementById('callbackForm');

        if (!callbackBtn || !callbackForm) return;

        // Открыть/закрыть форму по клику на кнопку
        callbackBtn.addEventListener('click', function(e) {
            e.stopPropagation();
            callbackForm.classList.toggle('active');
        });

        // Закрыть по крестику
        if (callbackClose) {
            callbackClose.addEventListener('click', function(e) {
                e.stopPropagation();
                callbackForm.classList.remove('active');
            });
        }

        // Закрыть при клике вне формы
        document.addEventListener('click', function(e) {
            if (!callbackForm.contains(e.target) && !callbackBtn.contains(e.target)) {
                callbackForm.classList.remove('active');
            }
        });

        // Закрыть по Escape
        document.addEventListener('keydown', function(e) {
            if (e.key === 'Escape') {
                callbackForm.classList.remove('active');
            }
        });
    })();
});