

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
        const card = document.createElement("a");
        card.className = "card";
        card.href = "listing.html?id=" + item.id;

        if (item.images.length > 0) {
            const img = document.createElement("img");
            img.src = API + item.images[0].image_url;
            img.alt = item.title;
            card.appendChild(img);
        }else{
            const div = document.createElement("div");
            div.className = "no-photo";
            div.textContent = "No Photo";
            card.appendChild(div);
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


loadCategories();
loadListing();