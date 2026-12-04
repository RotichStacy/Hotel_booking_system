# Development Log

 Starshine Hotel Room Booking System

| Stage | Topic Applied | What I Added/Changed | Challenges / Solution |
|---|---|---|---|
| 1 | Python Basics, Variables & Data Types | Set up Python, VS Code. Created the project folder and a first script.Stored hotel name, room prices and tax rate. Hard-coded one reservation and calculated the bill. (Version 1) | I had an issue setting up my project on github but with necessary guidelines I managed to set up |
| 2 | Input & Output, Operators | Used `input()`, `int()` and `float()`, and formatted the receipt with f-strings, used arithmetic for subtotal, discount and tax, and comparison operators for decisions (Version 2) | I learnt how to format money with ,.2f |
| 3 | Conditional Statements, Loops & Iteration | Added `if/elif/else` for room choice, invalid stays and long-stay discounts of 5% and 15%. (Version 3) Added a `while` menu so many actions can run before exit, and a `for` loop to list rooms. (Version 4) | I got syntax erroe because I left the : off a function line. i added it |
| 4 | Functions & Data Structures | Split the code into functions such as `calculate_bill` and `print_receipt`. (Version 5) Stored rooms and bookings as lists of dictionaries. An `available` flag prevents double booking. (Version 6) | "print_receipt" was missing "nights_stayed", so I added it to the parameter, I had to re-indent blocks after moving them into functions, int(input()) crashed on letters. I fixed it with try/except in get_int |
| 5 | File Handling & Error Handling| Saved and loaded data with JSON so bookings survive a restart. (Version 7) Added `get_int` and `get_text` to validate input, plus `try/except` for file problems. (Version 8)  | I used rooms[:] = so every module shares the same list |
| 6 | Modular Programming | Split the program into a `modules/` package with separate files for config, storage, validation, billing, rooms and bookings. (Version 9) | VS code's autocomplete changed my import. I retyped it as required |
| 7 | Testing & Refinement | Tested normal, boundary and invalid input, saved screenshots, and fixed bugs found. | --- |