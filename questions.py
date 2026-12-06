"""Question bank for the Python Quiz Game — Mirza Zubair, Project #19.

Four topics, 10 questions each (40 total). Every question has:
    "q"       — the question text
    "options" — exactly 4 answer options
    "answer"  — index (0-3) of the correct option in "options"
    "why"     — a one-line explanation shown after the player answers

The game shuffles the options every time a question is asked, so the
correct answer is never in the same place twice.
"""

QUESTION_BANK = {
    "Python": [
        {
            "q": "What does print('Hello') do in Python?",
            "options": [
                "Sends 'Hello' to a printer",
                "Displays 'Hello' on the screen",
                "Saves 'Hello' in a file",
                "Creates a variable called Hello",
            ],
            "answer": 1,
            "why": "print() writes its argument to the screen (standard output).",
        },
        {
            "q": "Which symbol starts a comment in Python?",
            "options": ["//", "<!--", "#", "--"],
            "answer": 2,
            "why": "Everything after # on a line is a comment and is ignored by Python.",
        },
        {
            "q": "What is the value of x after: x = 5 + 3 * 2 ?",
            "options": ["16", "11", "13", "10"],
            "answer": 1,
            "why": "Multiplication first: 3 * 2 = 6, then 5 + 6 = 11.",
        },
        {
            "q": "Which of these is a correct way to create a list?",
            "options": [
                "fruits = (apple, banana)",
                "fruits = [apple, banana]",
                "fruits = ['apple', 'banana']",
                "fruits = {apple, banana}",
            ],
            "answer": 2,
            "why": "Lists use square brackets []. Round brackets make a tuple, curly braces a set or dict.",
        },
        {
            "q": "What does len('Python') return?",
            "options": ["5", "6", "7", "0"],
            "answer": 1,
            "why": "len() counts characters: P-y-t-h-o-n is 6 letters.",
        },
        {
            "q": "What does input() always return?",
            "options": [
                "An integer",
                "A string",
                "A list",
                "Whatever type the user typed",
            ],
            "answer": 1,
            "why": "input() always returns a string — use int() to turn it into a number.",
        },
        {
            "q": "How do you define a function in Python?",
            "options": [
                "function my_func():",
                "def my_func():",
                "func my_func():",
                "define my_func():",
            ],
            "answer": 1,
            "why": "Functions are defined with the def keyword, followed by the name and ().",
        },
        {
            "q": "What is the difference between a list and a tuple?",
            "options": [
                "A list is ordered, a tuple is not",
                "A tuple can be changed, a list cannot",
                "A list can be changed, a tuple cannot",
                "There is no difference",
            ],
            "answer": 2,
            "why": "Lists are mutable (you can change them); tuples are immutable (fixed after creation).",
        },
        {
            "q": "Which loop runs a fixed number of times in Python?",
            "options": [
                "for i in range(5):",
                "while True:",
                "loop 5 times:",
                "repeat(5):",
            ],
            "answer": 0,
            "why": "for with range() repeats a known number of times; while repeats until a condition fails.",
        },
        {
            "q": "Why does Python care about indentation?",
            "options": [
                "It makes the code look pretty",
                "Indentation shows which lines belong to a block (like if or a loop)",
                "It makes the program run faster",
                "Python does not care about indentation",
            ],
            "answer": 1,
            "why": "Python uses indentation instead of { } to group statements into blocks.",
        },
    ],
    "Web Development": [
        {
            "q": "What does HTML stand for?",
            "options": [
                "Hyper Text Markup Language",
                "High Tech Modern Language",
                "Home Tool Markup Language",
                "Hyperlinks and Text Markup Language",
            ],
            "answer": 0,
            "why": "HTML = HyperText Markup Language — it structures the content of a web page.",
        },
        {
            "q": "Which HTML tag makes the biggest heading?",
            "options": ["<h6>", "<head>", "<h1>", "<header>"],
            "answer": 2,
            "why": "<h1> is the largest heading; <h6> is the smallest.",
        },
        {
            "q": "Which tag is used to create a link to another page?",
            "options": ["<link>", "<a>", "<href>", "<url>"],
            "answer": 1,
            "why": "The anchor tag <a href='...'> creates a link; href holds the address.",
        },
        {
            "q": "Which attribute gives an image its file to display?",
            "options": ["href", "link", "src", "alt"],
            "answer": 2,
            "why": "src (source) tells the browser which image file to load; alt is the fallback text.",
        },
        {
            "q": "What is CSS mainly used for?",
            "options": [
                "Storing data in a database",
                "Styling a web page — colours, layout, fonts",
                "Making the page interactive with buttons",
                "Writing the page's text content",
            ],
            "answer": 1,
            "why": "CSS (Cascading Style Sheets) controls how a page looks; JavaScript adds behaviour.",
        },
        {
            "q": "Which CSS property changes the text colour?",
            "options": ["font-color", "text-color", "color", "background-color"],
            "answer": 2,
            "why": "color sets the text colour; background-color colours the background behind it.",
        },
        {
            "q": "Which of these is a correct JavaScript variable declaration?",
            "options": [
                "var name = 'Mirza';",
                "variable name = 'Mirza';",
                "string name = 'Mirza';",
                "name := 'Mirza';",
            ],
            "answer": 0,
            "why": "var, let and const declare variables in JavaScript — 'variable' is not a keyword.",
        },
        {
            "q": "What does document.getElementById('title') do?",
            "options": [
                "Creates a new element with id 'title'",
                "Deletes the element with id 'title'",
                "Finds the element whose id is 'title'",
                "Changes the page title",
            ],
            "answer": 2,
            "why": "getElementById() finds one element by its id so JavaScript can read or change it.",
        },
        {
            "q": "Which symbol is used for a class selector in CSS?",
            "options": ["# (hash)", ". (dot)", "$ (dollar)", "* (star)"],
            "answer": 1,
            "why": ".card selects class='card'; # selects an id, * selects everything.",
        },
        {
            "q": "Where does the <title> of a web page appear?",
            "options": [
                "At the top of the page body",
                "In the browser tab",
                "In the address bar",
                "Nowhere — it is only for search engines",
            ],
            "answer": 1,
            "why": "<title> sits in <head> and shows as the text on the browser tab.",
        },
    ],
    "Databases & SQL": [
        {
            "q": "What does SQL stand for?",
            "options": [
                "Structured Query Language",
                "Simple Question Language",
                "Standard Quick Language",
                "Sequential Query Language",
            ],
            "answer": 0,
            "why": "SQL = Structured Query Language — the language used to talk to databases.",
        },
        {
            "q": "Which SQL statement gets data out of a table?",
            "options": ["GET", "FETCH", "SELECT", "SHOW"],
            "answer": 2,
            "why": "SELECT ... FROM table is how you read rows; GET and FETCH are not SQL statements.",
        },
        {
            "q": "What does the WHERE clause do in a SELECT?",
            "options": [
                "Sorts the results",
                "Limits the results to rows that match a condition",
                "Counts the rows",
                "Joins two tables",
            ],
            "answer": 1,
            "why": "WHERE filters rows — e.g. WHERE city = 'Gujrat' keeps only Gujrat rows.",
        },
        {
            "q": "Which statement adds a new row to a table?",
            "options": [
                "ADD ROW",
                "INSERT INTO",
                "CREATE ROW",
                "APPEND INTO",
            ],
            "answer": 1,
            "why": "INSERT INTO students VALUES (...) adds one new row to the table.",
        },
        {
            "q": "What is a primary key?",
            "options": [
                "The first column of a table",
                "A column (or columns) that uniquely identifies each row",
                "The password of the database",
                "The fastest column to search",
            ],
            "answer": 1,
            "why": "A primary key (like a reg. number) is unique for every row and never NULL.",
        },
        {
            "q": "Which clause sorts query results?",
            "options": ["SORT BY", "GROUP BY", "ORDER BY", "ARRANGE BY"],
            "answer": 2,
            "why": "ORDER BY marks DESC sorts highest marks first; GROUP BY groups rows instead.",
        },
        {
            "q": "What is a foreign key?",
            "options": [
                "A key from another database",
                "A column that links to the primary key of another table",
                "A secret key for admins only",
                "A column that cannot be changed",
            ],
            "answer": 1,
            "why": "A foreign key (e.g. student_id in a results table) points at another table's primary key.",
        },
        {
            "q": "Which statement changes existing data in a table?",
            "options": ["CHANGE", "MODIFY", "UPDATE", "EDIT"],
            "answer": 2,
            "why": "UPDATE students SET cgpa = 3.5 WHERE id = 1 — always use WHERE, or every row changes!",
        },
        {
            "q": "Which statement removes rows from a table?",
            "options": ["REMOVE", "DELETE FROM", "DROP ROW", "ERASE"],
            "answer": 1,
            "why": "DELETE FROM students WHERE id = 1 removes matching rows (DROP TABLE deletes the whole table).",
        },
        {
            "q": "In a table, what is a row also called?",
            "options": ["A field", "A record", "A column", "A schema"],
            "answer": 1,
            "why": "Each row is one record (one student); each column is a field (like name or marks).",
        },
    ],
    "Computer Basics": [
        {
            "q": "What does CPU stand for?",
            "options": [
                "Central Processing Unit",
                "Computer Personal Unit",
                "Central Program Utility",
                "Control Processing Unit",
            ],
            "answer": 0,
            "why": "The CPU is the 'brain' of the computer — it runs instructions.",
        },
        {
            "q": "What is RAM used for?",
            "options": [
                "Permanent storage of files",
                "Temporary memory for programs that are running",
                "Connecting to the internet",
                "Displaying images on screen",
            ],
            "answer": 1,
            "why": "RAM holds what you are working on right now; it empties when the computer turns off.",
        },
        {
            "q": "How many bytes are in 1 kilobyte (KB)?",
            "options": ["100", "1000", "1024", "10240"],
            "answer": 2,
            "why": "Computers count in powers of 2: 1 KB = 1024 bytes, 1 MB = 1024 KB.",
        },
        {
            "q": "Which of these is an operating system?",
            "options": ["Microsoft Word", "Google Chrome", "Linux", "Photoshop"],
            "answer": 2,
            "why": "An OS (Windows, Linux, macOS) manages the hardware; Word and Chrome are applications.",
        },
        {
            "q": "What does binary use to represent all data?",
            "options": [
                "Letters A–Z",
                "Only the digits 0 and 1",
                "Numbers 0–9",
                "Only the digits 1 and 2",
            ],
            "answer": 1,
            "why": "Everything in a computer is stored as 0s and 1s — off and on.",
        },
        {
            "q": "What is the main job of a web browser?",
            "options": [
                "To write HTML code",
                "To store websites on a server",
                "To fetch and display web pages",
                "To protect the computer from viruses",
            ],
            "answer": 2,
            "why": "A browser (Chrome, Firefox) requests pages from servers and shows them to you.",
        },
        {
            "q": "What does HTTP stand for?",
            "options": [
                "HyperText Transfer Protocol",
                "High Transfer Text Process",
                "Hyperlink Text Transport Program",
                "Home Tool Transfer Protocol",
            ],
            "answer": 0,
            "why": "HTTP is the set of rules browsers and servers use to exchange web pages.",
        },
        {
            "q": "Which file extension is a Python program?",
            "options": [".html", ".py", ".css", ".sql"],
            "answer": 1,
            "why": ".py files hold Python code; .html is a web page, .css styles it, .sql holds SQL.",
        },
        {
            "q": "Where are your files kept permanently on a computer?",
            "options": [
                "In RAM",
                "In the CPU cache",
                "On the hard drive / SSD",
                "In the monitor",
            ],
            "answer": 2,
            "why": "The hard drive or SSD keeps files after switch-off; RAM forgets everything.",
        },
        {
            "q": "What is an IP address?",
            "options": [
                "The password of a Wi-Fi network",
                "A unique number that identifies a device on a network",
                "The name of a website",
                "A type of computer virus",
            ],
            "answer": 1,
            "why": "Like a postal address: every device on a network has its own IP address (e.g. 192.168.1.5).",
        },
    ],
}


def all_topics():
    """Return the topic names in order."""
    return list(QUESTION_BANK.keys())


def questions_for(topic):
    """Return the question list for one topic, or all topics mixed.

    topic == "Mixed" returns every question from every topic.
    """
    if topic == "Mixed":
        mixed = []
        for name in all_topics():
            mixed.extend(QUESTION_BANK[name])
        return mixed
    return list(QUESTION_BANK[topic])
