document.addEventListener('DOMContentLoaded', function() {
    const profileLink = document.getElementById('profileLink');
    if (profileLink) {
        profileLink.addEventListener('click', function(e) {
            e.preventDefault();
            const token = localStorage.getItem('access_token');
            if (token) {
                window.location.href = 'profile.html';
            } else {
                window.location.href = 'authorization.html';
            }
        });
    }
});