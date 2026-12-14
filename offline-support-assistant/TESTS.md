parmis@Edari:/mnt/c/Users/IT/Desktop/intern-start/offline-support-assistant$ python3 main.py
Welcome to the Offline Support Assistant!

Available commands:
help <search text> - Search the FAQ
report - Create a new support ticket
status <ticket id> - Check a ticket
commands - Show this command guide
exit - Exit the program

Enter command: report

--- Create a Support Ticket ---
Enter ticket title: Python installation issue
Enter ticket description: I cannot run Python from my terminal.

Ticket created successfully!
Your ticket ID is: 2

Enter command: status 2

--- Ticket Information ---
ID: 2
Title: Python installation issue
Description: I cannot run Python from my terminal.
Status: Open

Enter command: report

--- Create a Support Ticket ---
Enter ticket title: Test ticket
Enter ticket description: Testing ticket description

Ticket created successfully!
Your ticket ID is: 3

Enter command: status 999
Ticket not found.

Enter command: status abc
Invalid ticket ID. Please enter a number.

Enter command: status  
Usage: status <ticket id>

Enter command: help

Available commands:
help <search text> - Search the FAQ
report - Create a new support ticket
status <ticket id> - Check a ticket
commands - Show this command guide
exit - Exit the program

Enter command: hello

Available commands:
help <search text> - Search the FAQ
report - Create a new support ticket
status <ticket id> - Check a ticket
commands - Show this command guide
exit - Exit the program

Enter command: commands

Available commands:
help <search text> - Search the FAQ
report - Create a new support ticket
status <ticket id> - Check a ticket
commands - Show this command guide
exit - Exit the program

Enter command: exit
Goodbye!
parmis@Edari:/mnt/c/Users/IT/Desktop/intern-start/offline-support-assistant$ python3 main.py
Welcome to the Offline Support Assistant!

Available commands:
help <search text> - Search the FAQ
report - Create a new support ticket
status <ticket id> - Check a ticket
commands - Show this command guide
exit - Exit the program

Enter command: status 2

--- Ticket Information ---
ID: 2
Title: Python installation issue
Description: I cannot run Python from my terminal.
Status: Open

Enter command: Git configuration issue

Available commands:
help <search text> - Search the FAQ
report - Create a new support ticket
status <ticket id> - Check a ticket
commands - Show this command guide
exit - Exit the program

Enter command: I need help configuring my Git username.

Available commands:
help <search text> - Search the FAQ
report - Create a new support ticket
status <ticket id> - Check a ticket
commands - Show this command guide
exit - Exit the program

Enter command: ^CTraceback (most recent call last):
  File "/mnt/c/Users/IT/Desktop/intern-start/offline-support-assistant/main.py", line 195, in <module>
    main()
  File "/mnt/c/Users/IT/Desktop/intern-start/offline-support-assistant/main.py", line 181, in main
    command = input("\nEnter command: ")
              ^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyboardInterrupt