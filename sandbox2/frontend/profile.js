 document.addEventListener('DOMContentLoaded', function () {
    const passwordInput = document.getElementById('password');
    const togglePasswordIcon = document.querySelector('#togglePassword i');
    
    const confirmPasswordInput = document.getElementById('confirmPassword');
    const toggleConfirmPasswordIcon = document.querySelector('#toggleConfirmPassword i');
    
    if (togglePasswordIcon && passwordInput) {
        togglePasswordIcon.addEventListener('click', function () {
            const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';
            passwordInput.setAttribute('type', type);
            this.classList.toggle('fa-eye');
            this.classList.toggle('fa-eye-slash');
        });
    }
    
    if (toggleConfirmPasswordIcon && confirmPasswordInput) {
        toggleConfirmPasswordIcon.addEventListener('click', function () {
            const type = confirmPasswordInput.getAttribute('type') === 'password' ? 'text' : 'password';
            confirmPasswordInput.setAttribute('type', type);
            this.classList.toggle('fa-eye');
            this.classList.toggle('fa-eye-slash');
        });
    }
});


document.addEventListener('DOMContentLoaded', async function () {
    const token = localStorage.getItem('access_token');

    if (!token) {
        window.location.href = 'authorization.html';
        return;
    }

    try {
        const response = await fetch('http://localhost:8000/profile', {
            headers: { 'Authorization': `Bearer ${token}` }
        });

        if (!response.ok) {
            throw new Error('Ошибка загрузки профиля');
        }

        const user = await response.json();
        
        document.getElementById('profile-name').value = user.name;
        document.getElementById('profile-email').value = user.email;

    } catch (error) {
        console.error(error);
    }
});