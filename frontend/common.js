const API = "https://campus-cart-api-cxed.onrender.com";

function imageSrc(url) {
    return url.startsWith("http") ? url : API + url;
}


function addLink(nav, icon, text, href) {
    const a = document.createElement("a");
    a.textContent = icon + "  " + text;
    a.href = href;

    const current = window.location.pathname.split("/").pop() || "index.html";
    if (href === current) {
        a.classList.add("active");
    }
    nav.appendChild(a);
}

function updateNav() {
    const nav = document.getElementById("nav");
    const saved = localStorage.getItem("token");
    const token = saved && tokenIsValid(saved) ? saved : null;

    nav.innerHTML = "";

    const brand = document.createElement("div");
    brand.className = "nav-brand";
    brand.textContent = "🛒 Campus Cart";
    nav.appendChild(brand);

    addLink(nav, "🏠", "Home", "index.html");
    

    if (token) {
        addLink(nav,"➕", "Post listing", "post.html");
        addLink(nav, "📦", "My listings", "mylistings.html");

        const logoutBtn = document.createElement("button");
        logoutBtn.textContent = "🚪  Logout";
        logoutBtn.className = "nav-logout";
        logoutBtn.addEventListener("click", () => {
            localStorage.removeItem("token");
            window.location.href = "index.html";
        });
        nav.appendChild(logoutBtn);
    } else {
        addLink(nav, "🔑", "Login", "login.html");
        addLink(nav, "📝", "Register", "register.html");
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

function tokenIsValid(token) {
    try {
        const payload = JSON.parse(atob(token.split(".")[1]));
        return payload.exp * 1000 > Date.now();
    } catch (e) {
        return false;
    }
}

setupMenu();
updateNav();