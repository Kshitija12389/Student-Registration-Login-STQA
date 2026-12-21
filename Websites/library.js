
// ==========================================
// ELEMENTS
// ==========================================

const searchInput = document.getElementById("searchBook");
const categoryFilter = document.getElementById("categoryFilter");
const noBooksMessage = document.getElementById("noBooksMessage");
const bookContainer = document.getElementById("bookContainer");


// ==========================================
// DEFAULT BOOKS
// ==========================================

const defaultBooks = [
    {
        id: 1,
        title: "Python Programming",
        author: "John Zelle",
        category: "programming"
    },
    {
        id: 2,
        title: "Database System Concepts",
        author: "Abraham Silberschatz",
        category: "database"
    },
    {
        id: 3,
        title: "Java: The Complete Reference",
        author: "Herbert Schildt",
        category: "programming"
    },
    {
        id: 4,
        title: "Introduction to Algorithms",
        author: "Thomas H. Cormen",
        category: "science"
    },
    {
        id: 5,
        title: "The Alchemist",
        author: "Paulo Coelho",
        category: "fiction"
    }
];


// ==========================================
// CATEGORY MANAGEMENT
// ==========================================

// Default categories
const defaultCategories = [
    "programming",
    "database",
    "science",
    "fiction"
];

// Get categories from localStorage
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

    return defaultCategories;
}

// Format category name
function formatCategory(category) {
    return category
        .split(" ")
        .map(function(word) {
            return word.charAt(0).toUpperCase() + word.slice(1);
        })
        .join(" ");
}

// Display categories in Student Library dropdown
function updateCategoryFilter() {
    const categories = getCategories();

    const previousSelection = categoryFilter.value;

    categoryFilter.innerHTML = "";

    const allOption = document.createElement("option");
    allOption.value = "all";
    allOption.textContent = "All Categories";

    categoryFilter.appendChild(allOption);

    categories.forEach(function(category) {
        const option = document.createElement("option");

        option.value = category;
        option.textContent = formatCategory(category);

        categoryFilter.appendChild(option);
    });

    // Keep previous selection if it still exists
    if (categories.includes(previousSelection)) {
        categoryFilter.value = previousSelection;
    } else {
        categoryFilter.value = "all";
    }
}


// ==========================================
// BOOK STORAGE
// ==========================================

// Get library books
function getLibraryBooks() {
    try {
        const savedBooks = JSON.parse(
            localStorage.getItem("libraryBooks")
        );

        if (Array.isArray(savedBooks)) {
            return savedBooks;
        }
    } catch (error) {
        console.error("Error loading library books:", error);
    }

    // Initialize default books if catalogue is not available
    localStorage.setItem(
        "libraryBooks",
        JSON.stringify(defaultBooks)
    );

    return defaultBooks;
}


// ==========================================
// STUDENT SESSION
// ==========================================

// Get currently logged-in student
function getCurrentStudent() {
    try {
        return JSON.parse(
            localStorage.getItem("currentStudent")
        );
    } catch (error) {
        return null;
    }
}


// Get borrowed books
function getBorrowedBooks() {
    try {
        const books = JSON.parse(
            localStorage.getItem("borrowedBooks")
        ) || [];

        return Array.isArray(books) ? books : [];

    } catch (error) {
        return [];
    }
}


// ==========================================
// DISPLAY BOOKS
// ==========================================

function displayBooks(books) {
    bookContainer.innerHTML = "";

    if (books.length === 0) {
        noBooksMessage.textContent =
            "No books found. Try a different search.";

        noBooksMessage.style.display = "block";

        return;
    }

    noBooksMessage.style.display = "none";

    const student = getCurrentStudent();
    const borrowedBooks = getBorrowedBooks();

    books.forEach(function(book) {

        const bookCard = document.createElement("div");

        bookCard.className = "book-card";

        bookCard.dataset.category = book.category.toLowerCase();


        // Book icon
        const bookIcon = document.createElement("div");

        bookIcon.className = "book-icon";

        bookIcon.textContent = "📘";


        // Book title
        const title = document.createElement("h3");

        title.textContent = book.title;


        // Book author
        const author = document.createElement("p");

        author.textContent = "Author: " + book.author;


        // Book category
        const category = document.createElement("p");

        category.textContent =
            "Category: " + formatCategory(book.category);


        // Availability
        const availability = document.createElement("span");

        availability.className = "available";

        availability.textContent = "Available";


        // Borrow button
        const borrowButton = document.createElement("button");

        borrowButton.className = "borrow-button";

        borrowButton.dataset.book = book.title;

        borrowButton.textContent = "Borrow Book";


        // Check whether current student already borrowed the book
        const alreadyBorrowed = student && borrowedBooks.some(
            function(item) {
                return item.studentEmail === student.email &&
                    item.bookTitle === book.title;
            }
        );

        if (alreadyBorrowed) {
            borrowButton.textContent = "Already Borrowed";

            borrowButton.disabled = true;
        }


        // Borrow button event
        borrowButton.addEventListener("click", function() {
            borrowBook(book.title, borrowButton);
        });


        // Add elements to card
        bookCard.appendChild(bookIcon);

        bookCard.appendChild(title);

        bookCard.appendChild(author);

        bookCard.appendChild(category);

        bookCard.appendChild(availability);

        bookCard.appendChild(borrowButton);


        // Add card to container
        bookContainer.appendChild(bookCard);

    });
}


// ==========================================
// SEARCH AND CATEGORY FILTER
// ==========================================

function filterBooks() {

    const searchText = searchInput.value
        .toLowerCase()
        .trim();

    const selectedCategory = categoryFilter.value;

    const books = getLibraryBooks();

    const filteredBooks = books.filter(function(book) {

        const matchesSearch =
            book.title.toLowerCase().includes(searchText) ||
            book.author.toLowerCase().includes(searchText);

        const matchesCategory =
            selectedCategory === "all" ||
            book.category.toLowerCase() === selectedCategory;

        return matchesSearch && matchesCategory;

    });

    displayBooks(filteredBooks);
}


// Search event
searchInput.addEventListener("input", filterBooks);


// Category filter event
categoryFilter.addEventListener("change", filterBooks);


// ==========================================
// BORROW BOOK FUNCTIONALITY
// ==========================================

function borrowBook(bookTitle, button) {

    const student = getCurrentStudent();

    if (!student || !student.email) {

        alert("Please login first to borrow a book.");

        return;
    }

    const borrowedBooks = getBorrowedBooks();

    const alreadyBorrowed = borrowedBooks.some(function(book) {

        return book.studentEmail === student.email &&
            book.bookTitle === bookTitle;

    });

    if (alreadyBorrowed) {

        alert("You have already borrowed this book.");

        button.textContent = "Already Borrowed";

        button.disabled = true;

        return;
    }


    // Save borrowed book
    borrowedBooks.push({

        studentEmail: student.email,

        studentName: student.name,

        bookTitle: bookTitle

    });

    localStorage.setItem(
        "borrowedBooks",
        JSON.stringify(borrowedBooks)
    );


    // Update button
    button.textContent = "Already Borrowed";

    button.disabled = true;


    alert("Book borrowed successfully!");

}


// ==========================================
// INITIALIZE LIBRARY
// ==========================================

// Load categories created by Admin
updateCategoryFilter();

// Display all library books
displayBooks(getLibraryBooks());
