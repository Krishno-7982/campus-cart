const API = "http://127.0.0.1:8000";


function updateNav() {
    const nav = document.getElementById("nav");
    const token = localStorage.getItem("token");

    nav.innerHTML = "";

    if (token) {
        const postLink = document.createElement("a");
        postLink.textContent = "Post listing";
        postLink.href = "post.html";
        nav.appendChild(postLink);


        const logoutBtn = document.createElement("button");
        logoutBtn.textContent = "Logout";
        logoutBtn.classList.add("logout-btn");

        logoutBtn.addEventListener("click", () => {
            localStorage.removeItem("token");
            window.location.reload();
        });

        nav.appendChild(logoutBtn);
    } else {
        const loginLink = document.createElement("a");
        loginLink.textContent = "Login";
        loginLink.href = "login.html";
        nav.appendChild(loginLink);
        
        const registerLink = document.createElement("a");
        registerLink.textContent = "Register";
        registerLink.href = "register.html";
        nav.appendChild(registerLink);
    }
}
updateNav();