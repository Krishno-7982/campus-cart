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
        // Send the token only if it is still valid, so the backend knows who is asking
        const saved = localStorage.getItem("token");
        const headers = {};
        if (saved && tokenIsValid(saved)) {
            headers["Authorization"] = "Bearer " + saved;
        }

        const response = await fetch(API + "/listings/" + id, { headers });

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
        console.error(err);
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
            img.src = imageSrc(image.image_url);
            img.alt = item.title;
            photos.appendChild(img);
        }
        container.appendChild(photos);
    }

    addText(container, "h2", item.title);
    if (item.status === "sold") {
        addText(container, "span", "Sold", "sold-tag");
    }
    addText(container, "p", "₹" + item.price, "price");
    addText(container, "p", item.category.name + " | " + item.condition.replace("_", " "), "meta");
    addText(container, "p", item.description, "description");

    addText(container, "h3", "Seller");
    addText(container, "p", item.seller.name);
    addText(container, "p", item.seller.hostel || "Day Scholar");

    
    const savedToken = localStorage.getItem("token");
    const loggedIn = savedToken && tokenIsValid(savedToken);

    if (loggedIn) {
        addText(container, "p", item.seller.phone || "Phone not provided");

        const link = item.seller.phone ? whatsAppLink(item.seller.phone, item.title) : null;
        if (link && item.status === "available") {
            const contact = document.createElement("a");
            contact.className = "contact-btn";
            contact.textContent = "Contact seller on WhatsApp";
            contact.href = link;
            contact.target = "_blank";
            contact.rel = "noopener";
            container.appendChild(contact);
        }
    } else {
        const prompt = document.createElement("a");
        prompt.className = "login-prompt";
        prompt.textContent = "Log in to see the seller's contact details";
        prompt.href = "login.html?next=" +
            encodeURIComponent(window.location.pathname + window.location.search);
        container.appendChild(prompt);
    }

    const reportBtn = document.createElement("button");
    reportBtn.className = "report-btn";
    reportBtn.textContent = "Report this listing";
    reportBtn.addEventListener("click", () => reportListing(item.id));
    container.appendChild(reportBtn);

    const reportMsg = document.createElement("p");
    reportMsg.id = "reportMsg";
    container.appendChild(reportMsg);
}

async function reportListing(listingId) {
    const reportMsg = document.getElementById("reportMsg");
    reportMsg.textContent = "";

    const saved = localStorage.getItem("token");
    if (!saved || !tokenIsValid(saved)) {
        window.location.href = "login.html?next=" + encodeURIComponent(window.location.pathname + window.location.search);
        return;
    }

    const reason = prompt("Why are you reporting this listing?");
    if (reason === null) return;
    if (reason.trim().length < 3) {
        reportMsg.textContent = "Please give a reason of at least 3 characters.";
        return;
    }

    try {
        const response = await fetch(API + "/listings/" + listingId + "/report", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": "Bearer " + saved,
            },
            body: JSON.stringify({ reason: reason.trim().slice(0, 300) }),
        });
        const data = await response.json();

        if (response.ok) {
            reportMsg.textContent = "Thank you. Your report was submitted.";
        } else if (typeof data.detail === "string") {
            reportMsg.textContent = data.detail;
        } else {
            reportMsg.textContent = "Could not submit the report.";
        }
    } catch (err) {
        console.error(err);
        reportMsg.textContent = "Cannot reach the server. Is the backend running?";
    }
}

function whatsAppLink(phone, title) {
    let digits = phone.replace(/\D/g, "");
    if (digits.length === 10) {
        digits = "91" + digits;
    }
    if (digits.length < 11) {
        return null;
    }
    const message = encodeURIComponent(`Hi, I am interested in your listing "${title}". Is it still available?`);
    return `https://wa.me/${digits}?text=${message}`;
}

loadListing();