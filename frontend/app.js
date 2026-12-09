
let selectedCategoryId = "";
let categories = [];

function makeChip(container, id, label) {
    const chip = document.createElement("button");
    chip.className = "chip" + (String(id) === String(selectedCategoryId) ? " active" : "");
    chip.textContent = label;
    chip.addEventListener("click", () => {
        selectedCategoryId = id;
        renderChips();
        loadListing();
    });
    container.appendChild(chip);
}

function renderChips() {
    const container = document.getElementById("chips");
    container.innerHTML = "";

    makeChip(container, "", "All");
    for (const category of categories) {
        makeChip(container, category.id, category.name);
    }
}

async function loadCategories() {
    const response = await fetch(API + "/categories/");
    categories = await response.json();
    renderChips();
}

async function loadListing() {
    const params = new URLSearchParams();

    const q = document.getElementById("search").value.trim();

    if (q) params.set("q", q);
    if (selectedCategoryId) params.set("category_id", selectedCategoryId);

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
            img.src = imageSrc(item.images[0].image_url);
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