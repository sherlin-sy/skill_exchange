const BASE_URL = "http://127.0.0.1:5000/auth";

function login() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    fetch("http://127.0.0.1:5000/auth/login", {
    method: "POST",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify({
        username: username,
        password: password
    })
})
    .then(res => res.json())
    .then(data => {
        if (data.message === "Login successful") {
            window.location.href = "home.html";
        } else {
            document.getElementById("message").innerText = "Invalid Login!";
        }
    });
}