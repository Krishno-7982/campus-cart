const API = "http://127.0.0.1:8000";

async function loadCategories() {
    const response = await fetch(API + "/categories/");
    const categories = await response.json();

    const select = document.getElementById("category");
    for (const category of categories) {
        const option = document.createElement("option");
        option.value = category.id;
        option.textContent = category.name;
        select.appendChild(option);
    }
}

async function loadListing() {
    const params = new URLSearchParams();

    const q = document.getElementById("search").value.trim();
    const categoryId = document.getElementById("category").value;

    if (q) params.set("q", q);
    if (categoryId) params.set("category_id", categoryId);

    const response = await fetch(API + "/listings/?" + params.toString());
    const data = await response.json();
    renderListing(data);
}

function addText(parent, tag, text) {
    const el = document.createElement(tag);
    el.textContent = text;
    parent.appendChild(el);
}

function renderListing(listings) {
    const container = document.getElementById("listings");
    container.innerHTML = "";

    if (listings.length === 0) {
        addText(container, "p", "No listings found.");
        return;
    }

    for (const item of listings) {
        const card = document.createElement("div");
        card.className = "card";

        if (item.images.length > 0) {
            const img = document.createElement("img");
            img.src = API + item.images[0].image_url;
            img.alt = item.title;
            card.appendChild(img);
        }

        addText(card, "h3", item.title);
        addText(card, "p", "₹" + item.price);
        addText(card, "p", item.category.name);
        addText(card, "p", item.seller.hostel || "Day Scholar");

        container.appendChild(card);
    }
}
document.getElementById("searchBtn").addEventListener("click", loadListing);
document.getElementById("search").addEventListener("keydown", (e) => {
    if (e.key === "Enter") loadListing();
});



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
loadCategories();
loadListing();