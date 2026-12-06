const msg = document.getElementById("message");
const id = new URLSearchParams(window.location.search).get("id");

function addText(parent, tag, text, className) {
    const el = document.createElement(tag);
    el.textContent = text;
    if (className) el.className = className;
    parent.appendChild(el);
}

async function loadListing() {
    if (id === null) {
        msg.textContent = "No listing selected.";
        return;
    }

    try {
        const response = await fetch(API + "/listings/" + id);

        if (response.status === 404) {
            msg.textContent = "Listing not found.";
            return;
        }
        if (!response.ok) {
            msg.textContent = "Could not load the listing.";
            return;
        }

        const data = await response.json();
        renderDetails(data);
    } catch (err) {
        msg.textContent = "Cannot reach the server. Is the backend running?";
    }
}

function renderDetails(item) {
    const container = document.getElementById("detail");
    container.innerHTML = "";

    if (item.images.length > 0) {
        const photos = document.createElement("div");
        photos.className = "photos";
        for (const image of item.images) {
            const img = document.createElement("img");
            img.src = API + image.image_url;
            img.alt = item.title;
            photos.appendChild(img);
        }
        container.appendChild(photos);
    }

    addText(container, "h2", item.title);
    if (item.status === "sold") {
        addText(container, "span", "Sold", "sold-tag");
    }
    addText(container, "p", "₹" + item.price);
    addText(container, "p", item.category.name + " | " + item.condition.replace("_", " "));
    addText(container, "p", item.description);

    addText(container, "h3", "Seller");
    addText(container, "p", item.seller.name);
    addText(container, "p", item.seller.hostel || "Day Scholar");
    addText(container, "p", item.seller.phone || "Phone not provided");
}

loadListing();