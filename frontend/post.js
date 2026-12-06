const API = "http://127.0.0.1:8000";

const token = localStorage.getItem("token");
if (!token) {
    window.location.href = "login.html";
}

const errorBox = document.getElementById("error");
const successBox = document.getElementById("success");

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

document.getElementById("postBtn").addEventListener("click", async () => {
    errorBox.textContent = "";
    successBox.textContent = "";

    const title = document.getElementById("title").value.trim();
    const description = document.getElementById("description").value.trim();
    const price = document.getElementById("price").value;
    const categoryId = document.getElementById("category").value;
    const condition = document.getElementById("condition").value;
    const originalPrice = document.getElementById("originalPrice").value;
    const ageMonths = document.getElementById("ageMonths").value;

    if (!title || !description || !price || !categoryId || !condition) {
        errorBox.textContent = "Please fill in all required fields.";
        return;
    }

    const body = {
        title,
        description,
        price: Number(price),
        category_id: Number(categoryId),
        condition,
        original_price: originalPrice ? Number(originalPrice) : null,
        age_months: ageMonths ? Number(ageMonths) : null,
    };

    try {
        const response = await fetch(API + "/listings/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": "Bearer " + token,
            },
            body: JSON.stringify(body),
        });
        const data = await response.json();

        if (response.ok) {
            const files = Array.from(document.getElementById("images").files).slice(0, 5);
            const failed = [];

            for (const file of files) {
                const formData = new FormData();
                formData.append("file", file);

                const imgResponse = await fetch(API + `/listings/${data.id}/images`, {
                    method: "POST",
                    headers: { "Authorization": "Bearer " + token },
                    body: formData,
                });

                if (!imgResponse.ok) {
                    const imgData = await imgResponse.json();
                    failed.push(`${file.name}: ${imgData.detail || "upload failed"}`);
                }
            }

            if (failed.length === 0) {
                successBox.textContent = "Listing posted!";
            } else {
                successBox.textContent = "Listing posted, but some images failed.";
                errorBox.textContent = failed.join(" | ");
            }
        } else if (response.status === 401) {
            localStorage.removeItem("token");
            window.location.href = "login.html";
        } else if (typeof data.detail === "string") {
            errorBox.textContent = data.detail;
        } else if (Array.isArray(data.detail)) {
            errorBox.textContent = data.detail[0].msg;
        } else {
            errorBox.textContent = "Could not post the listing.";
        }
    } catch (err) {
        errorBox.textContent = "Cannot reach the server. Is the backend running?";
    }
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