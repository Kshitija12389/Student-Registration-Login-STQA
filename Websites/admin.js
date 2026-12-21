
// ==========================================
// ELEMENTS
// ==========================================

const adminLoginForm = document.getElementById("adminLoginForm");
const adminLoginSection = document.getElementById("adminLoginSection");
const adminDashboard = document.getElementById("adminDashboard");
const adminLoginMessage = document.getElementById("adminLoginMessage");
const adminLogout = document.getElementById("adminLogout");

const addBookForm = document.getElementById("addBookForm");
const adminBookList = document.getElementById("adminBookList");
const noAdminBooks = document.getElementById("noAdminBooks");
const addBookMessage = document.getElementById("addBookMessage");

const addCategoryForm = document.getElementById("addCategoryForm");
const categoryNameInput = document.getElementById("categoryName");
const categoryMessage = document.getElementById("categoryMessage");
const adminCategoryList = document.getElementById("adminCategoryList");
const bookCategorySelect = document.getElementById("bookCategory");


// ==========================================
// DEFAULT CATEGORIES
// ==========================================

const defaultCategories = [
    "programming",
    "database",
    "science",
    "fiction"
];


// ==========================================
// CATEGORY STORAGE
// ==========================================

function getCategories() {
    try {
        const savedCategories = JSON.parse(
            localStorage.getItem("bookCategories")
        );

        if (Array.isArray(savedCategories)) {
            return savedCategories;
        }
    } catch (error) {
        console.error("Error loading categories:", error);
    }

    localStorage.setItem(
        "bookCategories",
        JSON.stringify(defaultCategories)
    );

    return [...defaultCategories];
}

function saveCategories(categories) {
    localStorage.setItem(
        "bookCategories",
        JSON.stringify(categories)
    );
}


// ==========================================
// MESSAGE FUNCTIONS
// ==========================================

function showLoginMessage(message, color) {
    adminLoginMessage.textContent = message;
    adminLoginMessage.style.color = color;
}

function showBookMessage(message, color) {
    addBookMessage.textContent = message;
    addBookMessage.style.color = color;
}

function showCategoryMessage(message, color) {
    categoryMessage.textContent = message;
    categoryMessage.style.color = color;
}


// ==========================================
// BOOK STORAGE
// ==========================================

function getLibraryBooks() {
    try {
        const books = JSON.parse(
            localStorage.getItem("libraryBooks")
        ) || [];

        return Array.isArray(books) ? books : [];

    } catch (error) {
        console.error("Error loading books:", error);
        return [];
    }
}

function saveLibraryBooks(books) {
    localStorage.setItem(
        "libraryBooks",
        JSON.stringify(books)
    );
}


// ==========================================
// FORMAT CATEGORY NAME
// ==========================================

function formatCategory(category) {
    return category
        .split(" ")
        .map(function(word) {
            return word.charAt(0).toUpperCase() + word.slice(1);
        })
        .join(" ");
}


// ==========================================
// DISPLAY CATEGORY DROPDOWN
// ==========================================

function updateCategoryDropdown() {
    const categories = getCategories();

    bookCategorySelect.innerHTML =
        '<option value="">Select Category</option>';

    categories.forEach(function(category) {
        const option = document.createElement("option");

        option.value = category;
        option.textContent = formatCategory(category);

        bookCategorySelect.appendChild(option);
    });
}


// ==========================================
// DISPLAY CATEGORY LIST
// ==========================================

function displayCategories() {
    const categories = getCategories();

    adminCategoryList.innerHTML = "";

    if (categories.length === 0) {
        adminCategoryList.textContent = "No categories available.";
        return;
    }

    categories.forEach(function(category) {
        const categoryItem = document.createElement("div");
        categoryItem.className = "admin-book-item";

        const categoryTitle = document.createElement("h3");
        categoryTitle.textContent = formatCategory(category);

        const removeButton = document.createElement("button");
        removeButton.textContent = "Remove Category";
        removeButton.className = "remove-book-button";

        removeButton.addEventListener("click", function() {
            removeCategory(category);
        });

        categoryItem.appendChild(categoryTitle);
        categoryItem.appendChild(removeButton);

        adminCategoryList.appendChild(categoryItem);
    });
}


// ==========================================
// ADD CATEGORY
// ==========================================

addCategoryForm.addEventListener("submit", function(event) {
    event.preventDefault();

    const category = categoryNameInput.value
        .trim()
        .toLowerCase()
        .replace(/\s+/g, " ");

    if (!category) {
        showCategoryMessage("Please enter a category name.", "red");
        return;
    }

    const categories = getCategories();

    const alreadyExists = categories.some(function(item) {
        return item.toLowerCase() === category;
    });

    if (alreadyExists) {
        showCategoryMessage("This category already exists.", "red");
        return;
    }

    categories.push(category);

    saveCategories(categories);

    addCategoryForm.reset();

    showCategoryMessage("Category added successfully!", "green");

    displayCategories();
    updateCategoryDropdown();
});


// ==========================================
// REMOVE CATEGORY
// ==========================================

function removeCategory(category) {
    const books = getLibraryBooks();

    const categoryInUse = books.some(function(book) {
        return book.category &&
            book.category.toLowerCase() === category.toLowerCase();
    });

    if (categoryInUse) {
        showCategoryMessage(
            "Cannot remove this category because books are assigned to it.",
            "red"
        );
        return;
    }

    const categories = getCategories();

    const updatedCategories = categories.filter(function(item) {
        return item !== category;
    });

    saveCategories(updatedCategories);

    showCategoryMessage("Category removed successfully!", "green");

    displayCategories();
    updateCategoryDropdown();
}


// ==========================================
// SHOW ADMIN DASHBOARD
// ==========================================

function showAdminDashboard(admin) {
    adminLoginSection.style.display = "none";
    adminDashboard.style.display = "block";

    adminLogout.style.display = "inline";

    const heading = adminDashboard.querySelector(".admin-heading h1");

    if (heading) {
        heading.textContent = "Welcome, " + admin.username + "!";
    }

    displayAdminBooks();
    displayCategories();
    updateCategoryDropdown();
}


// ==========================================
// SHOW ADMIN LOGIN FORM
// ==========================================

function showAdminLogin() {
    adminLoginSection.style.display = "block";
    adminDashboard.style.display = "none";

    adminLogout.style.display = "none";

    adminLoginForm.reset();
    adminLoginMessage.textContent = "";
}


// ==========================================
// ADMIN LOGIN
// ==========================================

adminLoginForm.addEventListener("submit", function(event) {
    event.preventDefault();

    const email = document.getElementById("adminEmail")
        .value.trim().toLowerCase();

    const password = document.getElementById("adminPassword").value;

    if (!email || !password) {
        showLoginMessage("Please enter email and password.", "red");
        return;
    }

    let admins = [];

    try {
        admins = JSON.parse(localStorage.getItem("admins")) || [];
    } catch (error) {
        admins = [];
    }

    const admin = admins.find(function(item) {
        return item.email.toLowerCase() === email &&
            item.password === password;
    });

    if (!admin) {
        showLoginMessage("Invalid email or password.", "red");
        return;
    }

    const currentAdmin = {
        username: admin.username,
        email: admin.email
    };

    localStorage.setItem(
        "currentAdmin",
        JSON.stringify(currentAdmin)
    );

    showLoginMessage(
        "Login successful! Welcome, " + admin.username + "!",
        "green"
    );

    setTimeout(function() {
        showAdminDashboard(currentAdmin);
    }, 500);
});


// ==========================================
// ADD NEW BOOK
// ==========================================

addBookForm.addEventListener("submit", function(event) {
    event.preventDefault();

    const title = document.getElementById("bookTitle")
        .value.trim();

    const author = document.getElementById("bookAuthor")
        .value.trim();

    const category = bookCategorySelect.value;

    if (!title || !author || !category) {
        showBookMessage("Please fill in all book details.", "red");
        return;
    }

    const books = getLibraryBooks();

    const existingBook = books.some(function(book) {
        return book.title.toLowerCase() === title.toLowerCase();
    });

    if (existingBook) {
        showBookMessage(
            "This book already exists in the catalogue.",
            "red"
        );
        return;
    }

    const newBook = {
        id: Date.now(),
        title: title,
        author: author,
        category: category
    };

    books.push(newBook);

    saveLibraryBooks(books);

    showBookMessage("Book added successfully!", "green");

    addBookForm.reset();

    displayAdminBooks();
});


// ==========================================
// DISPLAY BOOKS
// ==========================================

function displayAdminBooks() {
    const books = getLibraryBooks();

    adminBookList.innerHTML = "";

    if (books.length === 0) {
        noAdminBooks.style.display = "block";
        return;
    }

    noAdminBooks.style.display = "none";

    books.forEach(function(book) {
        const bookItem = document.createElement("div");
        bookItem.className = "admin-book-item";

        const bookDetails = document.createElement("div");

        const title = document.createElement("h3");
        title.textContent = book.title;

        const author = document.createElement("p");
        author.textContent = "Author: " + book.author;

        const category = document.createElement("p");
        category.textContent =
            "Category: " + formatCategory(book.category);

        bookDetails.appendChild(title);
        bookDetails.appendChild(author);
        bookDetails.appendChild(category);

        const removeButton = document.createElement("button");
        removeButton.textContent = "Remove Book";
        removeButton.className = "remove-book-button";

        removeButton.addEventListener("click", function() {
            removeBook(book.id);
        });

        bookItem.appendChild(bookDetails);
        bookItem.appendChild(removeButton);

        adminBookList.appendChild(bookItem);
    });
}


// ==========================================
// REMOVE BOOK
// ==========================================

function removeBook(bookId) {
    const books = getLibraryBooks();

    const updatedBooks = books.filter(function(book) {
        return book.id !== bookId;
    });

    saveLibraryBooks(updatedBooks);

    displayAdminBooks();
}


// ==========================================
// ADMIN LOGOUT
// ==========================================

adminLogout.addEventListener("click", function(event) {
    event.preventDefault();

    // Remove active admin session
    localStorage.removeItem("currentAdmin");

    // Return to login page
    window.location.replace("admin.html");
});


// ==========================================
// CHECK ADMIN SESSION
// ==========================================

function checkAdminSession() {
    let currentAdmin = null;

    try {
        currentAdmin = JSON.parse(
            localStorage.getItem("currentAdmin")
        );
    } catch (error) {
        localStorage.removeItem("currentAdmin");
    }

    if (currentAdmin && currentAdmin.email) {
        showAdminDashboard(currentAdmin);
    } else {
        showAdminLogin();
    }
}


// ==========================================
// INITIALIZE ADMIN PANEL
// ==========================================

checkAdminSession();
