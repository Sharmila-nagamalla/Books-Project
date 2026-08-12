import streamlit as st
import pandas as pd
import os


BOOK_FILE = "books.csv"
MEMBER_FILE = "members.csv"
ISSUE_FILE = "issues.csv"


# ============================================================
# BOOK CLASS
# ============================================================

class Book:

    def __init__(
        self,
        book_id,
        book_name,
        author,
        category,
        price,
        status="Available"
    ):
        self.book_id = book_id
        self.book_name = book_name
        self.author = author
        self.category = category
        self.price = price
        self.status = status

    def display_info(self):
        return f"{self.book_id} - {self.book_name}"


# ============================================================
# MEMBER CLASS
# ============================================================
class Member:

    def __init__(
        self,
        member_id,
        name,
        phone,
        email
    ):
        self.member_id = member_id
        self.name = name
        self.phone = phone
        self.email = email
    def display_info(self):
        return f"{self.member_id}-{self.name}"
# ============================================================
# CREATE CSV FILES
# ============================================================
def create_csv_files():

    if not os.path.exists(BOOK_FILE):

        books = pd.DataFrame(
            columns=[
                "book_id",
                "book_name",
                "author",
                "category",
                "price",
                "status"
            ]
        )
        books.to_csv(BOOK_FILE, index=False)
    if not os.path.exists(MEMBER_FILE):
        members = pd.DataFrame(
            columns=[
                "member_id",
                "name",
                "phone",
                "email"
            ]
        )
        members.to_csv(MEMBER_FILE, index=False)
    if not os.path.exists(ISSUE_FILE):
        issues = pd.DataFrame(
            columns=[
                "issue_id",
                "book_id",
                "member_id",
                "issue_date",
                "status"
            ]
        )
        issues.to_csv(ISSUE_FILE, index=False)
# ============================================================
# READ BOOKS
# ============================================================
def load_books():

    try:
        return pd.read_csv(
            BOOK_FILE,
            dtype=str
        )
    except Exception:
        return pd.DataFrame(
            columns=[
                "book_id",
                "book_name",
                "author",
                "category",
                "price",
                "status"
            ]
        )


# ============================================================
# READ MEMBERS
# ============================================================

def load_members():

    try:
        return pd.read_csv(
            MEMBER_FILE,
            dtype=str
        )

    except Exception:
        return pd.DataFrame(
            columns=[
                "member_id",
                "name",
                "phone",
                "email"
            ]
        )

# ============================================================
# READ ISSUES
# ============================================================

def load_issues():

    try:
        return pd.read_csv(
            ISSUE_FILE,
            dtype=str
        )

    except Exception:
        return pd.DataFrame(
            columns=[
                "issue_id",
                "book_id",
                "member_id",
                "issue_date",
                "status"
            ]
        )


# ============================================================
# ADD BOOK
# ============================================================

def add_book(
    book_id,
    book_name,
    author,
    category,
    price
):

    books = load_books()

    if book_id.strip() == "":
        return False, "Book ID cannot be empty."

    if book_name.strip() == "":
        return False, "Book name cannot be empty."

    if book_id in books["book_id"].values:
        return False, "Book ID already exists."

    if price < 0:
        return False, "Price cannot be negative."

    # Create Book object
    book = Book(
        book_id,
        book_name,
        author,
        category,
        price
    )

    new_book = pd.DataFrame(
        [{
            "book_id": book.book_id,
            "book_name": book.book_name,
            "author": book.author,
            "category": book.category,
            "price": book.price,
            "status": book.status
        }]
    )

    books = pd.concat(
        [books, new_book],
        ignore_index=True
    )

    books.to_csv(
        BOOK_FILE,
        index=False
    )

    return True, "Book added successfully."


# ============================================================
# UPDATE BOOK
# ============================================================

def update_book(
    book_id,
    book_name,
    author,
    category,
    price
):

    books = load_books()

    if book_id not in books["book_id"].values:
        return False, "Book not found."

    if book_name.strip() == "":
        return False, "Book name cannot be empty."

    if price < 0:
        return False, "Price cannot be negative."

    index = books.index[
        books["book_id"] == book_id
    ].tolist()[0]

    books.at[index, "book_name"] = book_name
    books.at[index, "author"] = author
    books.at[index, "category"] = category
    books.at[index, "price"] = price

    books.to_csv(
        BOOK_FILE,
        index=False
    )

    return True, "Book updated successfully."


# ============================================================
# DELETE BOOK
# ============================================================

def delete_book(book_id):

    books = load_books()

    if book_id not in books["book_id"].values:
        return False, "Book not found."

    book = books[
        books["book_id"] == book_id
    ].iloc[0]

    if book["status"] == "Issued":
        return False, (
            "This book cannot be deleted "
            "because it is currently issued."
        )

    books = books[
        books["book_id"] != book_id
    ]

    books.to_csv(
        BOOK_FILE,
        index=False
    )

    return True, "Book deleted successfully."


# ============================================================
# ADD MEMBER
# ============================================================

def add_member(
    member_id,
    name,
    phone,
    email
):

    members = load_members()

    if member_id.strip() == "":
        return False, "Member ID cannot be empty."

    if name.strip() == "":
        return False, "Member name cannot be empty."

    if member_id in members["member_id"].values:
        return False, "Member ID already exists."

    # Create Member object
    member = Member(
        member_id,
        name,
        phone,
        email
    )

    new_member = pd.DataFrame(
        [{
            "member_id": member.member_id,
            "name": member.name,
            "phone": member.phone,
            "email": member.email
        }]
    )

    members = pd.concat(
        [members, new_member],
        ignore_index=True
    )

    members.to_csv(
        MEMBER_FILE,
        index=False
    )

    return True, "Member added successfully."


# ============================================================
# UPDATE MEMBER
# ============================================================

def update_member(
    member_id,
    name,
    phone,
    email
):

    members = load_members()

    if member_id not in members["member_id"].values:
        return False, "Member not found."

    if name.strip() == "":
        return False, "Member name cannot be empty."

    index = members.index[
        members["member_id"] == member_id
    ].tolist()[0]

    members.at[index, "name"] = name
    members.at[index, "phone"] = phone
    members.at[index, "email"] = email

    members.to_csv(
        MEMBER_FILE,
        index=False
    )

    return True, "Member updated successfully."


# ============================================================
# DELETE MEMBER
# ============================================================

def delete_member(member_id):

    members = load_members()
    issues = load_issues()

    if member_id not in members["member_id"].values:
        return False, "Member not found."

    # Check active issued book
    active_issues = issues[
        (issues["member_id"] == member_id)
        &
        (issues["status"] == "Issued")
    ]

    if not active_issues.empty:
        return False, (
            "This member cannot be deleted "
            "because they have an active issued book."
        )

    members = members[
        members["member_id"] != member_id
    ]

    members.to_csv(
        MEMBER_FILE,
        index=False
    )

    return True, "Member deleted successfully."


# ============================================================
# ISSUE BOOK
# ============================================================

def issue_book(
    book_id,
    member_id,
    issue_date
):

    books = load_books()
    members = load_members()
    issues = load_issues()

    # Check book
    if book_id not in books["book_id"].values:
        return False, "Book does not exist."

    # Check member
    if member_id not in members["member_id"].values:
        return False, "Member does not exist."

    # Find book
    book_index = books.index[
        books["book_id"] == book_id
    ].tolist()[0]

    # Check status
    if books.at[book_index, "status"] == "Issued":
        return False, "This book is already issued."

    # Create Issue ID
    if issues.empty:
        issue_id = "1"

    else:

        issue_numbers = pd.to_numeric(
            issues["issue_id"],
            errors="coerce"
        )

        if issue_numbers.dropna().empty:
            issue_id = "1"

        else:
            issue_id = str(
                int(issue_numbers.max()) + 1
            )

    # Create issue record
    new_issue = pd.DataFrame(
        [{
            "issue_id": issue_id,
            "book_id": book_id,
            "member_id": member_id,
            "issue_date": str(issue_date),
            "status": "Issued"
        }]
    )

    issues = pd.concat(
        [issues, new_issue],
        ignore_index=True
    )

    # Change book status
    books.at[
        book_index,
        "status"
    ] = "Issued"

    # Save
    issues.to_csv(
        ISSUE_FILE,
        index=False
    )

    books.to_csv(
        BOOK_FILE,
        index=False
    )

    return True, "Book issued successfully."


# ============================================================
# RETURN BOOK
# ============================================================

def return_book(book_id):

    books = load_books()
    issues = load_issues()

    if book_id not in books["book_id"].values:
        return False, "Book does not exist."

    active_issues = issues[
        (issues["book_id"] == book_id)
        &
        (issues["status"] == "Issued")
    ]

    if active_issues.empty:
        return False, "This book is not currently issued."

    # Get issue record
    issue_index = active_issues.index[0]

    # Change issue status
    issues.at[
        issue_index,
        "status"
    ] = "Returned"

    # Find book
    book_index = books.index[
        books["book_id"] == book_id
    ].tolist()[0]

    # Change book status
    books.at[
        book_index,
        "status"
    ] = "Available"

    # Save
    issues.to_csv(
        ISSUE_FILE,
        index=False
    )

    books.to_csv(
        BOOK_FILE,
        index=False
    )

    return True, "Book returned successfully."


# ============================================================
# CREATE FILES
# ============================================================

create_csv_files()


# ============================================================
# STREAMLIT SETTINGS
# ============================================================

st.set_page_config(
    page_title="BookTrack",
    page_icon="📚",
    layout="wide"
)


# ============================================================
# APPLICATION TITLE
# ============================================================

st.title("📚 BookTrack")

st.write(
    "Library Management System"
)

st.write(
    "Python + Streamlit + Pandas + CSV"
)


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.title("📚 BookTrack")

menu = st.sidebar.radio(
    "Menu",
    [
        "🏠 Dashboard",
        "📚 Books",
        "👥 Members",
        "📕 Issue Book",
        "📗 Return Book",
        "📊 Reports"
    ]
)


# ============================================================
# DASHBOARD
# ============================================================

if menu == "🏠 Dashboard":

    st.header("🏠 Dashboard")

    books = load_books()
    members = load_members()

    total_books = len(books)
    total_members = len(members)

    available_books = len(
        books[
            books["status"] == "Available"
        ]
    )

    issued_books = len(
        books[
            books["status"] == "Issued"
        ]
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "📚 Total Books",
        total_books
    )

    col2.metric(
        "👥 Total Members",
        total_members
    )

    col3.metric(
        "✅ Available Books",
        available_books
    )

    col4.metric(
        "📕 Issued Books",
        issued_books
    )

    st.divider()

    st.subheader("Welcome to BookTrack")

    st.write(
        """
        This application manages books, members,
        book issues and book returns using CSV files.
        """
    )


# ============================================================
# BOOKS
# ============================================================

elif menu == "📚 Books":

    st.header("📚 Book Management")

    option = st.selectbox(
        "Select Operation",
        [
            "View Books",
            "Add Book",
            "Search Books",
            "Update Book",
            "Delete Book"
        ]
    )

    # --------------------------------------------------------
    # VIEW BOOKS
    # --------------------------------------------------------

    if option == "View Books":

        st.subheader("📚 All Books")

        books = load_books()

        if books.empty:
            st.info("No books available.")

        else:
            st.dataframe(
                books,
                use_container_width=True,
                hide_index=True
            )

    # --------------------------------------------------------
    # ADD BOOK
    # --------------------------------------------------------

    elif option == "Add Book":

        st.subheader("➕ Add Book")

        with st.form("add_book"):

            book_id = st.text_input(
                "Book ID"
            )

            book_name = st.text_input(
                "Book Name"
            )

            author = st.text_input(
                "Author"
            )

            category = st.text_input(
                "Category"
            )

            price = st.number_input(
                "Price",
                min_value=0.0,
                step=1.0
            )

            submit = st.form_submit_button(
                "➕ Add Book"
            )

            if submit:

                success, message = add_book(
                    book_id,
                    book_name,
                    author,
                    category,
                    price
                )

                if success:
                    st.success(message)
                else:
                    st.error(message)

    # --------------------------------------------------------
    # SEARCH BOOK
    # --------------------------------------------------------

    elif option == "Search Books":

        st.subheader("🔍 Search Books")

        search = st.text_input(
            "Enter Book ID, Name, Author or Category"
        )

        books = load_books()

        if search:

            result = books[
                books.astype(str)
                .apply(
                    lambda row:
                    row.str.contains(
                        search,
                        case=False,
                        na=False
                    ).any(),
                    axis=1
                )
            ]

            if result.empty:
                st.warning(
                    "No matching books found."
                )

            else:
                st.dataframe(
                    result,
                    use_container_width=True,
                    hide_index=True
                )

    # --------------------------------------------------------
    # UPDATE BOOK
    # --------------------------------------------------------

    elif option == "Update Book":

        st.subheader("✏️ Update Book")

        books = load_books()

        if books.empty:

            st.info("No books available.")

        else:

            book_ids = books[
                "book_id"
            ].tolist()

            selected_id = st.selectbox(
                "Select Book",
                book_ids
            )

            selected_book = books[
                books["book_id"] == selected_id
            ].iloc[0]

            with st.form("update_book"):

                book_name = st.text_input(
                    "Book Name",
                    selected_book["book_name"]
                )

                author = st.text_input(
                    "Author",
                    selected_book["author"]
                )

                category = st.text_input(
                    "Category",
                    selected_book["category"]
                )

                try:
                    price = float(
                        selected_book["price"]
                    )
                except:
                    price = 0.0

                price = st.number_input(
                    "Price",
                    min_value=0.0,
                    value=price,
                    step=1.0
                )

                submit = st.form_submit_button(
                    "✏️ Update Book"
                )

                if submit:

                    success, message = update_book(
                        selected_id,
                        book_name,
                        author,
                        category,
                        price
                    )

                    if success:
                        st.success(message)
                    else:
                        st.error(message)

    # --------------------------------------------------------
    # DELETE BOOK
    # --------------------------------------------------------

    elif option == "Delete Book":

        st.subheader("🗑️ Delete Book")

        books = load_books()

        if books.empty:

            st.info("No books available.")

        else:

            book_ids = books[
                "book_id"
            ].tolist()

            selected_id = st.selectbox(
                "Select Book",
                book_ids
            )

            if st.button(
                "🗑️ Delete Book",
                type="primary"
            ):

                success, message = delete_book(
                    selected_id
                )

                if success:
                    st.success(message)
                else:
                    st.warning(message)


# ============================================================
# MEMBERS
# ============================================================

elif menu == "👥 Members":

    st.header("👥 Member Management")

    option = st.selectbox(
        "Select Operation",
        [
            "View Members",
            "Add Member",
            "Search Members",
            "Update Member",
            "Delete Member"
        ]
    )

    # --------------------------------------------------------
    # VIEW MEMBERS
    # --------------------------------------------------------

    if option == "View Members":

        st.subheader("👥 All Members")

        members = load_members()

        if members.empty:
            st.info("No members available.")

        else:
            st.dataframe(
                members,
                use_container_width=True,
                hide_index=True
            )

    # --------------------------------------------------------
    # ADD MEMBER
    # --------------------------------------------------------

    elif option == "Add Member":

        st.subheader("➕ Add Member")

        with st.form("add_member"):

            member_id = st.text_input(
                "Member ID"
            )

            name = st.text_input(
                "Name"
            )

            phone = st.text_input(
                "Phone"
            )

            email = st.text_input(
                "Email"
            )

            submit = st.form_submit_button(
                "➕ Add Member"
            )

            if submit:

                success, message = add_member(
                    member_id,
                    name,
                    phone,
                    email
                )

                if success:
                    st.success(message)
                else:
                    st.error(message)

    # --------------------------------------------------------
    # SEARCH MEMBER
    # --------------------------------------------------------

    elif option == "Search Members":

        st.subheader("🔍 Search Members")

        search = st.text_input(
            "Enter Member ID, Name or Phone"
        )

        members = load_members()

        if search:

            result = members[
                members.astype(str)
                .apply(
                    lambda row:
                    row.str.contains(
                        search,
                        case=False,
                        na=False
                    ).any(),
                    axis=1
                )
            ]

            if result.empty:
                st.warning(
                    "No matching members found."
                )

            else:
                st.dataframe(
                    result,
                    use_container_width=True,
                    hide_index=True
                )

    # --------------------------------------------------------
    # UPDATE MEMBER
    # --------------------------------------------------------

    elif option == "Update Member":

        st.subheader("✏️ Update Member")

        members = load_members()

        if members.empty:

            st.info("No members available.")

        else:

            member_ids = members[
                "member_id"
            ].tolist()

            selected_id = st.selectbox(
                "Select Member",
                member_ids
            )

            selected_member = members[
                members["member_id"] == selected_id
            ].iloc[0]

            with st.form("update_member"):

                name = st.text_input(
                    "Name",
                    selected_member["name"]
                )

                phone = st.text_input(
                    "Phone",
                    selected_member["phone"]
                )

                email = st.text_input(
                    "Email",
                    selected_member["email"]
                )

                submit = st.form_submit_button(
                    "✏️ Update Member"
                )

                if submit:

                    success, message = update_member(
                        selected_id,
                        name,
                        phone,
                        email
                    )

                    if success:
                        st.success(message)
                    else:
                        st.error(message)

    # --------------------------------------------------------
    # DELETE MEMBER
    # --------------------------------------------------------

    elif option == "Delete Member":

        st.subheader("🗑️ Delete Member")

        members = load_members()

        if members.empty:

            st.info("No members available.")

        else:

            member_ids = members[
                "member_id"
            ].tolist()

            selected_id = st.selectbox(
                "Select Member",
                member_ids
            )

            if st.button(
                "🗑️ Delete Member",
                type="primary"
            ):

                success, message = delete_member(
                    selected_id
                )

                if success:
                    st.success(message)
                else:
                    st.warning(message)


# ============================================================
# ISSUE BOOK
# ============================================================

elif menu == "📕 Issue Book":

    st.header("📕 Issue Book")

    books = load_books()
    members = load_members()

    available_books = books[
        books["status"] == "Available"
    ]

    if available_books.empty:

        st.warning(
            "No books are currently available."
        )

    elif members.empty:

        st.warning(
            "No members are available."
        )

    else:

        with st.form("issue_book"):

            book_id = st.selectbox(
                "Select Book",
                available_books["book_id"].tolist()
            )

            member_id = st.selectbox(
                "Select Member",
                members["member_id"].tolist()
            )

            issue_date = st.date_input(
                "Issue Date"
            )

            submit = st.form_submit_button(
                "📕 Issue Book"
            )

            if submit:

                success, message = issue_book(
                    book_id,
                    member_id,
                    issue_date
                )

                if success:
                    st.success(message)
                else:
                    st.warning(message)


# ============================================================
# RETURN BOOK
# ============================================================

elif menu == "📗 Return Book":

    st.header("📗 Return Book")

    books = load_books()

    issued_books = books[
        books["status"] == "Issued"
    ]

    if issued_books.empty:

        st.info(
            "No books are currently issued."
        )

    else:

        book_id = st.selectbox(
            "Select Issued Book",
            issued_books["book_id"].tolist()
        )

        selected_book = issued_books[
            issued_books["book_id"] == book_id
        ].iloc[0]

        st.write(
            "Book Name:",
            selected_book["book_name"]
        )

        st.write(
            "Author:",
            selected_book["author"]
        )

        if st.button(
            "📗 Return Book",
            type="primary"
        ):

            success, message = return_book(
                book_id
            )

            if success:
                st.success(message)
            else:
                st.warning(message)


# ============================================================
# REPORTS
# ============================================================

elif menu == "📊 Reports":

    st.header("📊 Reports")

    books = load_books()
    members = load_members()
    issues = load_issues()

    # --------------------------------------------------------
    # BOOK REPORT
    # --------------------------------------------------------

    st.subheader("📚 Book Report")

    total_books = len(books)

    available_books = len(
        books[
            books["status"] == "Available"
        ]
    )

    issued_books = len(
        books[
            books["status"] == "Issued"
        ]
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Books",
        total_books
    )

    col2.metric(
        "Available Books",
        available_books
    )

    col3.metric(
        "Issued Books",
        issued_books
    )

    # --------------------------------------------------------
    # CATEGORY REPORT
    # --------------------------------------------------------

    st.subheader("📚 Category Report")

    if books.empty:

        st.info("No books available.")

    else:

        category_report = (
            books["category"]
            .value_counts()
            .reset_index()
        )

        category_report.columns = [
            "Category",
            "Book Count"
        ]

        st.dataframe(
            category_report,
            use_container_width=True,
            hide_index=True
        )

    # --------------------------------------------------------
    # MEMBER REPORT
    # --------------------------------------------------------

    st.subheader("👥 Member Report")

    st.metric(
        "Total Members",
        len(members)
    )

    # --------------------------------------------------------
    # ISSUE REPORT
    # --------------------------------------------------------

    st.subheader("📕 Issue Report")

    total_issues = len(issues)

    returned_books = len(
        issues[
            issues["status"] == "Returned"
        ]
    )

    current_issues = len(
        issues[
            issues["status"] == "Issued"
        ]
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Issue Records",
        total_issues
    )

    col2.metric(
        "Returned Books",
        returned_books
    )

    col3.metric(
        "Currently Issued",
        current_issues
    )

    if not issues.empty:

        st.subheader("📋 Issue Records")

        st.dataframe(
            issues,
            use_container_width=True,
            hide_index=True
        )


# ============================================================
# FOOTER
# ============================================================

st.sidebar.divider()

st.sidebar.write(
    "BookTrack Library Management System"
)

st.sidebar.write(
    "Powered By RaviVarma"
)
