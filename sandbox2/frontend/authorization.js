 document.addEventListener('DOMContentLoaded', function () {
    const passwordInput = document.getElementById('password');
    const togglePasswordIcon = document.querySelector('#togglePassword i');

     togglePasswordIcon.addEventListener('click', function () {
         const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';
         passwordInput.setAttribute('type', type);
        this.classList.toggle('fa-eye');
         this.classList.toggle('fa-eye-slash');
      });
       passwordInput.value = '';
 });


document.addEventListener('DOMContentLoaded', function () {
    document.getElementById('loginBtn').addEventListener('click', async function() {
        const email = document.getElementById('email').value;
        const password = document.getElementById('password').value;

        if (!email || !password) {
            alert('Заполните все поля');
            return;
        }

        try {
            const response = await fetch('http://localhost:8000/login', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username: email, password: password })
            });

            const data = await response.json();

            if (!response.ok) {
                alert(data.detail || 'Неверный email или пароль');
                return;
            }

            localStorage.setItem('access_token', data.access_token);
            window.location.href = 'profile.html';

        } catch (error) {
            console.error(error);
            alert('Ошибка соединения с сервером');
        }
    });
});