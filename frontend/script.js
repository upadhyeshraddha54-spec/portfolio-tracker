const API_URL = "http://127.0.0.1:8000";

// =====================
// PAGE LOAD
// =====================

window.onload = function () {

    const token = localStorage.getItem("token");
    const role = localStorage.getItem("role");

    if (token) {

        if (role === "admin") {
            window.location.href = "admin.html";
        } else {
            showDashboard();
            loadInvestments();
        }

    } else {
        showLogin();
    }
};

// =====================
// UI FUNCTIONS
// =====================

function showLogin() {

    document.getElementById("loginSection").style.display = "block";
    document.getElementById("registerSection").style.display = "none";
    document.getElementById("dashboardSection").style.display = "none";
}

function showRegister() {

    document.getElementById("loginSection").style.display = "none";
    document.getElementById("registerSection").style.display = "block";
    document.getElementById("dashboardSection").style.display = "none";
}

function showDashboard() {

    document.getElementById("loginSection").style.display = "none";
    document.getElementById("registerSection").style.display = "none";
    document.getElementById("dashboardSection").style.display = "block";
}

function logout() {

    localStorage.clear();
    location.reload();
}

// =====================
// REGISTER
// =====================

async function registerUser() {

    const name = document.getElementById("register_name").value.trim();
    const email = document.getElementById("register_email").value.trim();
    const password = document.getElementById("register_password").value.trim();

    const roleElement = document.getElementById("register_role");

    const role = roleElement
        ? roleElement.value
        : "user";

    if (!name || !email || !password) {

        alert("Please fill all fields");
        return;
    }

    try {

        const response = await fetch(
            `${API_URL}/api/v1/auth/register`,
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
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
        if (!response.ok) {

            alert(
                data.detail ||
                data.message ||
                "Registration Failed"
            );

            return;
        }

        alert("Registration Successful");

        showLogin();

    } catch (error) {

        console.error(error);

        alert("Server Error");
    }
}

// =====================
// LOGIN
// =====================

async function login() {


const email =
    document.getElementById("email").value.trim();

const password =
    document.getElementById("password").value.trim();

if (!email || !password) {

    alert("Please enter email and password");
    return;
}

try {

    const response = await fetch(
        `${API_URL}/api/v1/auth/login`,
        {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                email,
                password
            })
        }
    );

    const data = await response.json();

    if (!response.ok) {

        alert(
            data.detail ||
            data.message ||
            "Invalid Credentials"
        );

        return;
    }

    localStorage.setItem(
        "token",
        data.access_token
    );

    localStorage.setItem(
    "role",
    data.role || "user"
);

    localStorage.setItem(
        "name",
        data.name
    );

    alert("Login Successful");

    if (data.role === "admin") {

        window.location.href = "admin.html";

    } else {

        showDashboard();
        loadInvestments();
    }

} catch (error) {

    console.error(error);

    alert("Cannot connect to backend");
}


}
// =====================
// LOAD INVESTMENTS
// =====================

async function loadInvestments() {

    const token =
        localStorage.getItem("token");

    try {

        const response = await fetch(
            `${API_URL}/api/v1/investments/`,
            {
                headers: {
                    Authorization: `Bearer ${token}`
                }
            }
        );

        const data = await response.json();

        const list =
            document.getElementById("investmentList");

        list.innerHTML = "";

        let total = 0;

        data.forEach(item => {

            total +=
                item.quantity *
                item.buy_price;

            const li =
                document.createElement("li");

            li.innerHTML = `
            <div class="investment-card">
                <h4>${item.asset_name}</h4>

                <p>Category: ${item.asset_type}</p>
                <p>Units: ${item.quantity}</p>
                <p>Price: ₹${item.buy_price}</p>

                <button onclick="editInvestment(
                    ${item.id},
                    '${item.asset_name}',
                    '${item.asset_type}',
                    ${item.quantity},
                    ${item.buy_price}
                )">
                    Edit
                </button>

                <button onclick="deleteInvestment(${item.id})">
                    Delete
                </button>
            </div>
            `;

            list.appendChild(li);
        });

        document.getElementById(
            "portfolioValue"
        ).innerText =
            `₹${total.toFixed(2)}`;

    } catch (error) {

        console.error(error);
    }
}

// =====================
// EDIT INVESTMENT
// =====================

async function editInvestment(
    id,
    asset_name,
    asset_type,
    quantity,
    buy_price
) {

    const newName =
        prompt("Asset Name", asset_name);

    if (!newName) return;

    const newType =
        prompt("Asset Type", asset_type);

    if (!newType) return;

    const newQty =
        prompt("Quantity", quantity);

    const newPrice =
        prompt("Price", buy_price);

    const token =
        localStorage.getItem("token");

    await fetch(
        `${API_URL}/api/v1/investments/${id}`,
        {
            method: "PUT",

            headers: {
                "Content-Type": "application/json",
                Authorization: `Bearer ${token}`
            },

            body: JSON.stringify({
                asset_name: newName,
                asset_type: newType,
                quantity: Number(newQty),
                buy_price: Number(newPrice)
            })
        }
    );

    loadInvestments();
}

// =====================
// DELETE INVESTMENT
// =====================

async function deleteInvestment(id) {

    if (!confirm("Delete Investment?")) {
        return;
    }

    const token =
        localStorage.getItem("token");

    await fetch(
        `${API_URL}/api/v1/investments/${id}`,
        {
            method: "DELETE",

            headers: {
                Authorization: `Bearer ${token}`
            }
        }
    );

    loadInvestments();
}