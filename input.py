def main():
    # Step 1: Create input.txt
    with open("input.txt", "w") as f:
        f.write("Python makes file handling easy.\n")
        f.write("You can read and write files.\n")
        f.write("Error handling is important.\n")
        f.write("File I/O is powerful.\n")
        f.write("Practice makes perfect.\n")

    # Step 2: Ask user for filename
    filename = input("Enter the filename to process: ")

    try:
        # Step 3: Read file
        with open(filename, "r") as f:
            content = f.read()

        # Step 4: Process content
        word_count = len(content.split())
        content_upper = content.upper()

        # Step 5: Write to output.txt
        with open("output.txt", "w") as f:
            f.write("=== PROCESSED TEXT ===\n")
            f.write(content_upper + "\n\n")
            f.write(f"Word Count: {word_count}\n")

        # Step 6: Success message
        print("? Success! 'output.txt' has been created.")

    except FileNotFoundError:
        print("? Error: File not found. Try again.")
    except Exception as e:
        print(f"?? Unexpected error: {e}")

if __name__ == "__main__":
    main()
