// Подтверждение необратимых действий: форма с атрибутом data-confirm
document.addEventListener('submit', function (event) {
    var message = event.target.getAttribute('data-confirm');
    if (message && !window.confirm(message)) {
        event.preventDefault();
    }
});

// В поле количества нельзя вводить знаки и буквы: только цифры
document.addEventListener('keydown', function (event) {
    if (event.target.classList.contains('input-number') && ['e', 'E', '+', '-', '.', ','].indexOf(event.key) !== -1) {
        event.preventDefault();
    }
});
