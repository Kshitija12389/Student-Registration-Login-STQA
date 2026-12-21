
const adminRegistrationForm = document.getElementById("adminRegistrationForm");
const adminRegisterMessage = document.getElementById("adminRegisterMessage");

adminRegistrationForm.addEventListener("submit", function(event) {
    event.preventDefault();

    const username = document.getElementById("adminUsername").value.trim();
    const email = document.getElementById("adminEmail").value.trim().toLowerCase();
    const password = document.getElementById("adminRegPassword").value;

    // Check empty fields
    if (!username || !email || !password) {
        showAdminMessage("Please fill in all fields.", "red");
        return;
    }

    // Validate email
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if (!emailPattern.test(email)) {
        showAdminMessage("Please enter a valid email address.", "red");
        return;
    }

    // Validate password
    const passwordPattern = /^(?=.*[A-Za-z])(?=.*\d)(?=.*[^A-Za-z0-9]).{8,}$/;

    if (!passwordPattern.test(password)) {
        showAdminMessage(
            "Password must contain at least 8 characters, a letter, a number and a special character.",
            "red"
        );
        return;
    }

    // Get existing admins
    let admins = [];

    try {
        admins = JSON.parse(localStorage.getItem("admins")) || [];

        if (!Array.isArray(admins)) {
            admins = [];
        }
    } catch (error) {
        admins = [];
    }

    // Check duplicate email
    const existingAdmin = admins.find(function(admin) {
        return admin.email === email;
    });

    if (existingAdmin) {
        showAdminMessage("This email is already registered.", "red");
        return;
    }

    // Save new admin
    const newAdmin = {
        username: username,
        email: email,
        password: password
    };

    admins.push(newAdmin);

    localStorage.setItem("admins", JSON.stringify(admins));

    showAdminMessage("Admin registration successful!", "green");

    adminRegistrationForm.reset();
});

// Display messages
function showAdminMessage(message, color) {
    adminRegisterMessage.textContent = message;
    adminRegisterMessage.style.color = color;
}
