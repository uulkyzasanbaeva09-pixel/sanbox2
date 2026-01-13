document.addEventListener('DOMContentLoaded', function () 
{
   const passwordInput = document.getElementById('password');
   const togglePasswordIcon = document.querySelector('#togglePassword i');

  const confirmPasswordInput = document.getElementById('confirmPassword');
  const toggleConfirmPasswordIcon = document.querySelector('#toggleConfirmPassword i');

   togglePasswordIcon.addEventListener('click', function () {
      const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';    
        passwordInput.setAttribute('type', type);
      this.classList.toggle('fa-eye');
      this.classList.toggle('fa-eye-slash');

});

   toggleConfirmPasswordIcon.addEventListener('click', function () {
       const type = confirmPasswordInput.getAttribute('type') === 'password' ? 'text' : 'password';
      confirmPasswordInput.setAttribute('type', type);
      this.classList.toggle('fa-eye');
      this.classList.toggle('fa-eye-slash');
  });

   const passwordStrengthIndicator = document.getElementById('passwordStrengthIndicator');
   const strengthBar = document.getElementById('strengthBar');

  function checkPasswordStrength(password) {
      let score = 0;

      if (password.length >= 8) score += 1;
     if (password.length >= 12) score += 1;

      if (/[a-z]/.test(password)) score += 1;
       if (/[A-Z]/.test(password)) score += 1;
       if (/[0-9]/.test(password)) score += 1;
       if (/[^A-Za-z0-9]/.test(password)) score += 1;

       return score;
   }

   function updateStrengthIndicator(score) {
       let width, className;

       if (score <= 2) {
           width = '33%';
           className = 'weak';
       } else if (score <= 4) {
           width = '66%';
           className = 'medium';
       } else {
           width = '100%';
           className = 'strong';
       }

       strengthBar.style.width = width;
       strengthBar.className = `strength-bar ${className}`;
   }

   passwordInput.addEventListener('input', function() {
       const password = this.value;
       const score = checkPasswordStrength(password);
       updateStrengthIndicator(score);
   });

   passwordInput.addEventListener('blur', function() {
       if (!this.value) {
           strengthBar.style.width = '0';
       }
   });

   passwordInput.addEventListener('focus', function() {
       if (this.value) {
           const score = checkPasswordStrength(this.value);
           updateStrengthIndicator(score);
       }
   });
      passwordInput.value = '';
 });

document.getElementById('registerBtn').addEventListener('click', async function() {
    const name = document.getElementById('name').value
    const email = document.getElementById('email').value
    const password = document.getElementById('password').value
    const confirmPassword = document.getElementById('confirmPassword').value

    if (name === '' | email === '' | password === '' | confirmPassword === '') {
        alert('Вы заполнили не все поля')
        return
    } else if (password != confirmPassword) {
        alert('Ошибка, пароли не совпадают')
        console.log(password, confirmPassword)
        return
    }

    try {
        const response = await fetch('http://localhost:8000/register', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                name: name,
                email: email,
                password: password
            })
        })

        const data = await response.json()

        if (!response.ok) {
            alert(data.detail)
            return
        }

        window.location.href = 'authorization.html'
    } catch (error) {
        console.log(error)
        alert("Ошибка соединения с сервером")
    }
})