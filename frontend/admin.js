const API_URL = "http://127.0.0.1:8000";

window.onload = function () {
    const token = localStorage.getItem("token");

    if (!token) {
        alert("Please login first");
        window.location.href = "index.html";
        return;
    }

    loadStats();
    loadUsers();
};

function logout() {
    localStorage.clear();
    window.location.href = "index.html";
}

async function loadStats() {
    try {
        const token = localStorage.getItem("token");

        const response = await fetch(
            `${API_URL}/api/v1/admin/stats`,
            {
                headers: {
                    Authorization: `Bearer ${token}`
                }
            }
        );

        const data = await response.json();

        document.getElementById("totalAccounts").innerText =
            data.total_accounts || 0;

        document.getElementById("totalUsers").innerText =
            data.total_users || 0;

        document.getElementById("totalAdmins").innerText =
            data.total_admins || 0;

        document.getElementById("totalInvestments").innerText =
            data.total_investments || 0;

    } catch (error) {
        console.error(error);
    }
}

async function loadUsers() {
    try {
        const token = localStorage.getItem("token");

        const response = await fetch(
            `${API_URL}/api/v1/admin/users`,
            {
                headers: {
                    Authorization: `Bearer ${token}`
                }
            }
        );

        const users = await response.json();

        const list = document.getElementById("userList");

        list.innerHTML = "";

        users.forEach(user => {
            const li = document.createElement("li");

            li.innerHTML = `
                <strong>${user.name}</strong> |
                ${user.email} |
                ${user.role}
            `;

            list.appendChild(li);
        });

    } catch (error) {
        console.error(error);
    }
}

async function createUser() {
    try {
        const token = localStorage.getItem("token");

        const name =
            document.getElementById("new_name").value;

        const email =
            document.getElementById("new_email").value;

        const password =
            document.getElementById("new_password").value;

        const role =
            document.getElementById("new_role").value;

        const response = await fetch(
            `${API_URL}/api/v1/admin/users`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    Authorization: `Bearer ${token}`
                },
                body: JSON.stringify({
                    name,
                    email,
                    password,
                    role
                })
            }
        );

        const data = await response.json();

        alert(data.message || "User Created");

        loadUsers();
        loadStats();

    } catch (error) {
        console.error(error);
        alert("Error creating user");
    }
}