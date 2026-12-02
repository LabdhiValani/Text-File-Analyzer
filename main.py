import os
import sys
from datetime import datetime
from text_processor import TextAnalyzer


def read_text_file(filename):
    """Reads a text file with exception handling for missing or empty files."""
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Error: File '{filename}' does not exist.")
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()
    if not content.strip():
        raise ValueError(f"Error: File '{filename}' is empty.")
    return content


def backup_file(original_filename, content):
    """Copies the original content to a user-named backup file without overwriting the original."""
    backup_name = input("Enter backup file name (e.g., backup.txt):\n>> ").strip()
    if not backup_name:
        print("Backup file name cannot be empty.")
        return
    if os.path.abspath(backup_name) == os.path.abspath(original_filename):
        print("Error: Backup file name cannot be the same as the original file.")
        return

    with open(backup_name, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Backup successfully saved to '{backup_name}'.")


def save_report(original_filename, analyzer):
    """Saves all analysis results with the current date and time to a report file."""
    report_name = input("Enter report file name (e.g., report.txt):\n>> ").strip()
    if not report_name:
        report_name = "report.txt"
    if os.path.abspath(report_name) == os.path.abspath(original_filename):
        print("Error: Report file name cannot overwrite the original file.")
        return

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines, words, chars = analyzer.get_statistics()
    unique_words = analyzer.get_unique_words()
    freq_dict, top_five = analyzer.get_word_frequencies()
    emails = analyzer.extract_emails()

    with open(report_name, "w", encoding="utf-8") as f:
        f.write("========================================\n")
        f.write("       TEXT FILE ANALYZER REPORT        \n")
        f.write("========================================\n")
        f.write(f"Source File : {original_filename}\n")
        f.write(f"Generated On: {timestamp}\n\n")

        f.write("--- 1. FILE STATISTICS ---\n")
        f.write(f"Lines      : {lines}\n")
        f.write(f"Words      : {words}\n")
        f.write(f"Characters : {chars}\n\n")

        f.write("--- 2. EXTRACTED EMAIL IDs ---\n")
        if emails:
            for email in emails:
                f.write(f"- {email}\n")
        else:
            f.write("No email IDs found.\n")
        f.write("\n")

        f.write("--- 3. TOP 5 MOST FREQUENT WORDS ---\n")
        for rank, (word, count) in enumerate(top_five, start=1):
            f.write(f"{rank}. {word}: {count}\n")
        f.write("\n")

        f.write("--- 4. ALL WORD FREQUENCIES ---\n")
        for word, count in freq_dict.items():
            f.write(f"{word}: {count}\n")
        f.write("\n")

        f.write("--- 5. UNIQUE WORDS (ALPHABETICAL) ---\n")
        f.write(", ".join(unique_words) + "\n")

    print(f"Report saved to '{report_name}' at {timestamp}.")


def display_menu():
    print("\n==== TEXT FILE ANALYZER ====")
    print("1. Display file")
    print("2. Backup file")
    print("3. File statistics")
    print("4. Unique words")
    print("5. Word frequency")
    print("6. Search a word")
    print("7. Extract email IDs")
    print("8. Save report")
    print("0. Exit")


def main():
    filename = input("Enter file name:\n>> ").strip()
    try:
        content = read_text_file(filename)
        analyzer = TextAnalyzer(content)
    except (FileNotFoundError, ValueError) as e:
        print(e)
        sys.exit(1)

    while True:
        display_menu()
        try:
            choice = int(input("Enter your choice:\n>> "))
        except ValueError:
            print("Invalid choice. Please enter a number from 0 to 8.")
            continue

        if choice == 1:
            print("\n--- File Contents ---")
            print(content)

        elif choice == 2:
            backup_file(filename, content)

        elif choice == 3:
            lines, words, chars = analyzer.get_statistics()
            print(f"Lines     : {lines}")
            print(f"Words     : {words}")
            print(f"Characters: {chars}")

        elif choice == 4:
            unique_words = analyzer.get_unique_words()
            print(", ".join(unique_words))

        elif choice == 5:
            freq_dict, top_five = analyzer.get_word_frequencies()
            print("\nWord Frequencies:")
            for word, count in freq_dict.items():
                print(f"  {word}: {count}")
            print("\nTop 5 Most Frequent Words:")
            for rank, (word, count) in enumerate(top_five, start=1):
                print(f"  {rank}. {word} ({count} times)")

        elif choice == 6:
            query = input("Enter word:\n>> ")
            word, count = analyzer.search_word(query)
            print(f"'{word}' occurs {count} times.")

        elif choice == 7:
            emails = analyzer.extract_emails()
            if emails:
                for email in emails:
                    print(email)
            else:
                print("No email IDs found.")

        elif choice == 8:
            save_report(filename, analyzer)

        elif choice == 0:
            print("Exiting Text File Analyzer. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 0 to 8.")


if __name__ == "__main__":
    main()