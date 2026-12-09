const token = localStorage.getItem("token");
const msg = document.getElementById("message");

if (!token) {
    window.location.href = "login.html";
}

function addText(parent, tag, text, className) {
    const el = document.createElement(tag);
    el.textContent = text;
    if (className) el.className = className;
    parent.appendChild(el);
}

async function loadMine() {
    msg.textContent = "";
    try {
        const response = await fetch(API + "/listings/me", {
            headers: { "Authorization": "Bearer " + token },
        });

        if (response.status === 401) {
            localStorage.removeItem("token");
            window.location.href = "login.html";
            return;
        }
        if (!response.ok) {
            msg.textContent = "Could not load your listings.";
            return;
        }

        const data = await response.json();
        renderMine(data);
    }catch (error) {
    console.error(error);
    msg.textContent = "Something went wrong while loading your listings.";
}
}

async function markSold(id) {
    const response = await fetch(API + "/listings/" + id + "/sold", {
        method: "PATCH",
        headers: { "Authorization": "Bearer " + token },
    });
    if (!response.ok) {
        const data = await response.json();
        msg.textContent = data.detail || "Could not mark as sold.";
        return;
    }
    loadMine();
}

async function deleteListing(id) {
    if (!confirm("Delete this listing?")) return;

    const response = await fetch(API + "/listings/" + id, {
        method: "DELETE",
        headers: { "Authorization": "Bearer " + token },
    });
    if (!response.ok) {
        const data = await response.json();
        msg.textContent = data.detail || "Could not delete the listing.";
        return;
    }
    loadMine();
}

function renderMine(listings) {
    const container = document.getElementById("listings");
    container.innerHTML = "";

    if (listings.length === 0) {
        addText(container, "p", "You haven't posted anything yet.");
        return;
    }

    for (const item of listings) {
        const card = document.createElement("div");
        card.className = "card";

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

        const link = document.createElement("a");
        link.href = "listing.html?id=" + item.id;
        addText(link, "h3", item.title);
        card.appendChild(link);

        addText(card, "p", "₹" + item.price, "price");
        addText(card, "p", item.category.name);

        if (item.status === "sold") {
            addText(card, "span", "Sold", "sold-tag");
        }

        const actions = document.createElement("div");
        actions.className = "actions";

        if (item.status === "available") {
            const soldBtn = document.createElement("button");
            soldBtn.textContent = "Mark sold";
            soldBtn.className = "btn-sold";
            soldBtn.addEventListener("click", () => markSold(item.id));
            actions.appendChild(soldBtn);
        }

        const deleteBtn = document.createElement("button");
        deleteBtn.textContent = "Delete";
        deleteBtn.className = "btn-delete";
        deleteBtn.addEventListener("click", () => deleteListing(item.id));
        actions.appendChild(deleteBtn);

        card.appendChild(actions);
        container.appendChild(card);
    }
}

if (token) {
    loadMine();
}