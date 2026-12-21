
const studentName = document.getElementById("studentName");
const studentEmail = document.getElementById("studentEmail");
const borrowedBooksList = document.getElementById("borrowedBooksList");
const noBorrowedBooks = document.getElementById("noBorrowedBooks");

let currentStudent;

try {
    currentStudent = JSON.parse(localStorage.getItem("currentStudent"));
} catch (error) {
    currentStudent = null;
}

// Check login status
if (!currentStudent || !currentStudent.email) {
    alert("Please login first to view your borrowed books.");
    window.location.href = "login.html";
} else {
    studentName.textContent = "Student Name: " + currentStudent.name;
    studentEmail.textContent = "Email Address: " + currentStudent.email;

    displayBorrowedBooks();
}

// Display borrowed books
function displayBorrowedBooks() {
    borrowedBooksList.innerHTML = "";

    let borrowedBooks = [];

    try {
        borrowedBooks = JSON.parse(localStorage.getItem("borrowedBooks")) || [];
    } catch (error) {
        borrowedBooks = [];
    }

    if (!Array.isArray(borrowedBooks)) {
        borrowedBooks = [];
    }

    const myBooks = borrowedBooks.filter(book =>
        book.studentEmail === currentStudent.email
    );

    if (myBooks.length === 0) {
        noBorrowedBooks.style.display = "block";
        return;
    }

    noBorrowedBooks.style.display = "none";

    myBooks.forEach(function(book) {
        const bookCard = document.createElement("div");
        bookCard.className = "borrowed-book-card";

        const title = document.createElement("h3");
        title.textContent = book.bookTitle;

        const status = document.createElement("p");
        status.textContent = "Status: Borrowed";

        const returnButton = document.createElement("button");
        returnButton.textContent = "Return Book";
        returnButton.className = "return-button";

        returnButton.addEventListener("click", function() {
            returnBook(book.bookTitle);
        });

        bookCard.appendChild(title);
        bookCard.appendChild(status);
        bookCard.appendChild(returnButton);

        borrowedBooksList.appendChild(bookCard);
    });
}

// Return a book
function returnBook(bookTitle) {
    const confirmReturn = confirm(
        "Are you sure you want to return " + bookTitle + "?"
    );

    if (!confirmReturn) {
        return;
    }

    let borrowedBooks = [];

    try {
        borrowedBooks = JSON.parse(localStorage.getItem("borrowedBooks")) || [];
    } catch (error) {
        borrowedBooks = [];
    }

    borrowedBooks = borrowedBooks.filter(book =>
        !(book.studentEmail === currentStudent.email &&
          book.bookTitle === bookTitle)
    );

    localStorage.setItem(
        "borrowedBooks",
        JSON.stringify(borrowedBooks)
    );

    alert("Book returned successfully!");

    displayBorrowedBooks();
}
