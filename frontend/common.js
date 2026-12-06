const API = "http://127.0.0.1:8000";

function addLink(nav, text, href) {
    const a = document.createElement("a");
    a.textContent = text;
    a.href = href;
    nav.appendChild(a);
}

function updateNav() {
    const nav = document.getElementById("nav");
    const token = localStorage.getItem("token");

    nav.innerHTML = "";

    addLink(nav, "Home", "index.html");

    if (token) {
        addLink(nav, "Post listing", "post.html");
        addLink(nav, "My listings", "mylistings.html");

        const logoutBtn = document.createElement("button");
        logoutBtn.textContent = "Logout";
        logoutBtn.addEventListener("click", () => {
            localStorage.removeItem("token");
            window.location.href = "index.html";
        });
        nav.appendChild(logoutBtn);
    } else {
        addLink(nav, "Login", "login.html");
        addLink(nav, "Register", "register.html");
    }
}


function setupMenu() {
    const header = document.querySelector("header");
    const nav = document.getElementById("nav");

    const menuBtn = document.createElement("button");
    menuBtn.id = "menuBtn";
    menuBtn.textContent = "☰";
    header.prepend(menuBtn);

    const overlay = document.createElement("div");
    overlay.id = "overlay";
    document.body.appendChild(overlay);

    function toggle(open) {
        nav.classList.toggle("open", open);
        overlay.classList.toggle("show", open);
    }

    menuBtn.addEventListener("click", () => toggle(true));
    overlay.addEventListener("click", () => toggle(false));
}


updateNav();
setupMenu();
updateNav();