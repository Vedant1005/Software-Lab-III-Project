# Initialize a dictionary to store the categorized emails
email_data = {
    'students': [],
    'professors': []
}

# 1. Ask the user how many emails they will enter
try:
    num_emails = int(input("How many email addresses will you be entering? "))
except ValueError:
    print("Invalid input. Please enter a number.")
    # Exit the program if the input is not a number
    exit()

print("-" * 20) # A separator for cleaner output

# 2. Get the email addresses from the user
for i in range(num_emails):
    # Prompt for each email and strip whitespace/convert to lowercase for consistency
    email = input(f"Enter email #{i+1}: ").strip().lower()

    # Check if the email ends with the student or professor domain
    if email.endswith('@student.college.edu'):
        email_data['students'].append(email)
    elif email.endswith('@prof.college.edu'):
        email_data['professors'].append(email)
    else:
        print(f" -> '{email}' has an unrecognized format and will be ignored.")

print("\n--- Analysis Complete ---")

# 3. Analyze the collected data and print the appropriate message
student_count = len(email_data['students'])
prof_count = len(email_data['professors'])

if prof_count > 0:
    print("There were some professor addresses entered. 👨‍🏫")
else:
    print("All the valid addresses entered are student addresses. 🎓")

# 4. Count and display the number of addresses for each category
print(f"\nTotal student addresses: {student_count}")
print(f"Total professor addresses: {prof_count}")

# 5. Display the final dictionary
print("\n--- Data Dictionary ---")
print(email_data)