/**
 * Основные скрипты Maxzonoff.
 *
 * Навигация, анимации, калькулятор, AJAX запросы.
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

    // === Калькулятор стоимости ===
    const calculatorForms = document.querySelectorAll('.calculator-form');

    calculatorForms.forEach(form => {
        form.addEventListener('submit', async function(e) {
            e.preventDefault();

            const formData = new FormData(form);
            const data = {
                calculation_type_id: formData.get('calculation_type_id'),
                works: []
            };

            // Собираем данные о работах
            form.querySelectorAll('.work-item').forEach(item => {
                const workId = item.dataset.workId;
                const quantity = item.querySelector('.work-quantity').value;
                const materialId = item.querySelector('.material-select')?.value;

                if (quantity > 0) {
                    data.works.push({
                        work_id: workId,
                        quantity: quantity,
                        material_id: materialId
                    });
                }
            });

            try {
                const response = await fetch('/calculator/api/calculate/', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'X-CSRFToken': getCookie('csrftoken')
                    },
                    body: JSON.stringify(data)
                });

                const result = await response.json();

                if (result.success) {
                    showCalculationResult(result);
                } else {
                    showError('Ошибка расчета: ' + result.error);
                }
            } catch (error) {
                showError('Ошибка соединения');
            }
        });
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
     * Показывает результат расчета.
     * @param {Object} result - Данные результата
     */
    function showCalculationResult(result) {
        const modal = document.getElementById('calculationModal');
        const totalPrice = modal.querySelector('.total-price');
        const detailsList = modal.querySelector('.calculation-details');

        totalPrice.textContent = result.total_price.toLocaleString('ru-RU') + ' ₽';

        detailsList.innerHTML = result.details.map(item => `
            <div class="calculation-item">
                <span>${item.work_name} (${item.quantity} ${item.unit})</span>
                <span>${item.total.toLocaleString('ru-RU')} ₽</span>
            </div>
        `).join('');

        const bsModal = new bootstrap.Modal(modal);
        bsModal.show();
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

    // === Табы в калькуляторе ===
    const calcTabs = document.querySelectorAll('.calc-tab');

    calcTabs.forEach(tab => {
        tab.addEventListener('click', function() {
            const target = this.dataset.target;

            calcTabs.forEach(t => t.classList.remove('active'));
            this.classList.add('active');

            document.querySelectorAll('.calc-content').forEach(content => {
                content.classList.remove('active');
            });

            document.getElementById(target).classList.add('active');
        });
    });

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