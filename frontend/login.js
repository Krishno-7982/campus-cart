
const loginBtn = document.getElementById("loginBtn");
const errorBox = document.getElementById("error");

const savedToken = localStorage.getItem("token");
if (savedToken && tokenIsValid(savedToken)) {
    window.location.href = "index.html";
} else if (savedToken) {
    localStorage.removeItem("token");  
}


loginBtn.addEventListener("click", async () => {
    errorBox.textContent = "";

    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;

    try {
        const response = await fetch(API + "/user/login", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ email, password }),
        });
        const data = await response.json();

        if (response.ok) {
            localStorage.setItem("token", data.access_token);
            const next = new URLSearchParams(window.location.search).get("next");
            window.location.href = next && next.startsWith("/") ? next : "index.html";
        } else {
            errorBox.textContent =
                typeof data.detail === "string" ? data.detail : (data.error || "Login failed");
        }
    } catch (err) {
        errorBox.textContent = "Cannot reach the server. Is the backend running?";
    }
});