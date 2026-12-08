

const registerBtn = document.getElementById("registerBtn");
const errorBox = document.getElementById("error");
const successBox = document.getElementById("success");

const savedToken = localStorage.getItem("token");
if (savedToken && tokenIsValid(savedToken)) {
    window.location.href = "index.html";
} else if (savedToken) {
    localStorage.removeItem("token");  
}


registerBtn.addEventListener("click", async () => {
    errorBox.textContent = "";
    successBox.textContent = "";

    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;
    const phone = document.getElementById("phone").value.trim();
    const hostel = document.getElementById("hostel").value.trim();

    try {
        const response = await fetch(API + "/user/register", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                name,
                email,
                password,
                phone: phone || null,
                hostel: hostel || null,
            }),
        });
        const data = await response.json();

        if (response.ok) {
            successBox.textContent =
                "Account created. Check your email for the verification link, then log in.";
        } else if (typeof data.detail === "string") {
            errorBox.textContent = data.detail;
        } else if (Array.isArray(data.detail)) {
            errorBox.textContent = data.detail[0].msg;
        } else {
            errorBox.textContent = data.error || "Registration failed";
        }
    } catch (err) {
        errorBox.textContent = "Cannot reach the server. Is the backend running?";
    }
});
