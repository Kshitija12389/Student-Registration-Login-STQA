
const studentName = document.getElementById("studentName");
const studentEmail = document.getElementById("studentEmail");
const totalBorrowed = document.getElementById("totalBorrowed");
const currentlyBorrowed = document.getElementById("currentlyBorrowed");
const logoutButton = document.getElementById("logoutButton");

// ==========================================
// GET LOGGED-IN STUDENT
// ==========================================

function getCurrentStudent() {
    try {
        return JSON.parse(localStorage.getItem("currentStudent"));
    } catch (error) {
        return null;
    }
}

const currentStudent = getCurrentStudent();

// Check login status
if (!currentStudent || !currentStudent.email) {
    alert("Please login first to access the dashboard.");
    window.location.href = "login.html";
} else {

    // Display student details
    studentName.textContent = currentStudent.name;
    studentEmail.textContent = "Email: " + currentStudent.email;

    // ==========================================
    // UPDATE DASHBOARD STATISTICS
    // ==========================================

    function updateDashboardStats() {

        // Get all library books
        let libraryBooks = [];

        try {
            libraryBooks = JSON.parse(
                localStorage.getItem("libraryBooks")
            ) || [];
        } catch (error) {
            libraryBooks = [];
        }

        if (!Array.isArray(libraryBooks)) {
            libraryBooks = [];
        }

        // Get borrowed books
        let borrowedBooks = [];

        try {
            borrowedBooks = JSON.parse(
                localStorage.getItem("borrowedBooks")
            ) || [];
        } catch (error) {
            borrowedBooks = [];
        }

        if (!Array.isArray(borrowedBooks)) {
            borrowedBooks = [];
        }

        // Get books borrowed by current student
        const myBooks = borrowedBooks.filter(function(book) {
            return book.studentEmail === currentStudent.email;
        });

        // Update statistics
        totalBorrowed.textContent = libraryBooks.length;
        currentlyBorrowed.textContent = myBooks.length;
    }

    // Update statistics when dashboard loads
    updateDashboardStats();

    // Update when returning to dashboard using browser navigation
    window.addEventListener("pageshow", updateDashboardStats);

    // Update if localStorage changes in another browser tab
    window.addEventListener("storage", updateDashboardStats);
}


// ==========================================
// LOGOUT FUNCTIONALITY
// ==========================================

logoutButton.addEventListener("click", function(event) {

    event.preventDefault();

    const confirmLogout = confirm(
        "Are you sure you want to logout?"
    );

    if (confirmLogout) {

        localStorage.removeItem("currentStudent");

        alert("You have logged out successfully.");

        window.location.href = "login.html";
    }
});
