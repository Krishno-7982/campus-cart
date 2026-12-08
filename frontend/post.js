const token = localStorage.getItem("token");
if (!token) {
    window.location.href = "login.html?next=" + encodeURIComponent(window.location.pathname + window.location.search);
}

const errorBox = document.getElementById("error");
const successBox = document.getElementById("success");



let selectedFiles = [];

const MAX_FILES = 5;
const MAX_SIZE = 5 * 1024 * 1024;
const ALLOWED = ["image/jpeg", "image/png", "image/webp"];

const dropzone = document.getElementById("dropzone");
const fileInput = document.getElementById("images");
const previews = document.getElementById("previews");

function addFiles(fileList) {
    errorBox.textContent = "";

    for (const file of fileList) {
        if (selectedFiles.length >= MAX_FILES) {
            errorBox.textContent = "You can add up to 5 photos.";
            break;
        }
        if (!ALLOWED.includes(file.type)) {
            errorBox.textContent = file.name + ": only JPEG, PNG or WebP images.";
            continue;
        }
        if (file.size > MAX_SIZE) {
            errorBox.textContent = file.name + ": must be under 5 MB.";
            continue;
        }
        selectedFiles.push(file);
    }
    renderPreviews();
}

function renderPreviews() {
    previews.innerHTML = "";

    selectedFiles.forEach((file, index) => {
        const box = document.createElement("div");
        box.className = "preview";

        const img = document.createElement("img");
        img.src = URL.createObjectURL(file);
        img.alt = file.name;
        box.appendChild(img);

        const removeBtn = document.createElement("button");
        removeBtn.type = "button";
        removeBtn.textContent = "×";
        removeBtn.addEventListener("click", () => {
            selectedFiles.splice(index, 1);
            renderPreviews();
        });
        box.appendChild(removeBtn);

        previews.appendChild(box);
    });
}


fileInput.addEventListener("change", () => {
    addFiles(fileInput.files);
    fileInput.value = "";  
});


dropzone.addEventListener("dragover", (e) => {
    e.preventDefault();
    dropzone.classList.add("dragover");
});
dropzone.addEventListener("dragleave", () => {
    dropzone.classList.remove("dragover");
});
dropzone.addEventListener("drop", (e) => {
    e.preventDefault();
    dropzone.classList.remove("dragover");
    addFiles(e.dataTransfer.files);
});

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


const postBtn = document.getElementById("postBtn");

postBtn.addEventListener("click", async () => {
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

    postBtn.disabled = true;   // stops accidental double posts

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
            const failed = [];

            for (const file of selectedFiles) {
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

            // clear the photos and the form for the next listing
            selectedFiles = [];
            renderPreviews();
            document.querySelectorAll(".auth-box input, .auth-box textarea").forEach((el) => {
                if (el.type !== "file") el.value = "";
            });
            document.getElementById("category").value = "";
            document.getElementById("condition").value = "";
        } else if (response.status === 401) {
            localStorage.removeItem("token");
            window.location.href = "login.html?next=" + encodeURIComponent(window.location.pathname + window.location.search);
        } else if (typeof data.detail === "string") {
            errorBox.textContent = data.detail;
        } else if (Array.isArray(data.detail)) {
            errorBox.textContent = data.detail[0].msg;
        } else {
            errorBox.textContent = "Could not post the listing.";
        }
    } catch (err) {
        console.error(err);
        errorBox.textContent = "Cannot reach the server. Is the backend running?";
    } finally {
        postBtn.disabled = false;
    }
});

loadCategories();