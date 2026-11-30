# Programming Assessment Task

## Learning Outcomes
- Devise a solution to a problem using code
- Gain familiarity with the fundamental concepts required for your course
- Practice using a version control system

In this task we are going to build a simple command line interface (CLI) to mimic an online banking system. The user will be able to perform some basic actions, such as checking their balance or withdrawing funds. Although a real banking system would be connected to a database of customers we won't have that here; we'll provide some example customers for you to use.

This exercise can be completed using the concepts covered in the Introduction to Python video course, so if you are unsure of how to do something you can look back at the lessons for inspiration. If you know of another way to solve the problem feel free to use it, but make sure to explain your solution using comments!

The flowchart below gives an overall view of the process our banking system will follow:

![](flowchart.png)

## Instructions

### Setup

- Create a file called `banking_system.py` to work in.
- Copy the contents of `customers.py` into your new file. This will provide some example customers to test your code with.
- Add yourself to the list of customers.
- Initialise a Git repository in the directory you are working in.

### Requirements

- The system should display a welcome message to the user then prompt them to enter their PIN.
- If the user enters an incorrect PIN an error message should be shown before the user can try again.
- If the user enters a valid PIN (ie. one which matches a customer) the system should greet the customer by name (eg. `"Hello Colin!")
- After a valid PIN has been entered the customer should be shown five options and asked to pick one:
  - **Check balance**: Display the customer's balance.
  - **Make a withdrawal**: Ask the customer how much they would like to withdraw then remove that amount from their account. If they don't have enough show an error message.
  - **Contact customer service**: Display an email address/phone number for customer services.
  - **Change PIN**: Ask the user for a new 4-digit PIN. If the new PIN is the wrong length show an error message.
  - **Exit**: Stop the program.
- After the action has been carried out the user should be presented with the list of options again.

### Submission

- Create a **public** repository on GitHub and upload your code to it.
- Send us the url for the repository (`www.github.com/your-username/repository-name`).

### Tips

- Any value collected using the `input()` function will be a String. You can convert it into a number if necessary using the `int()` function.
- If you are finding it challenging to structure your code, consider using [pseudocode](https://www.ilearnengineering.com/computer/what-is-pseudocode-and-why-do-we-use-it-in-programming). This will give you a framework to think about the problem in plain English before diving into Python.
- It's OK to use online resources such as the [Python documentation](https://docs.python.org/3/) or [StackOverflow](https://stackoverflow.com/) to get help, but please don't blindly copy/paste things from there without trying to understand them first. This applies to tools like ChatGPT too!
