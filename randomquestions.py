# import random

# # Your custom list of questions
# questions = [
#     # "Majority Element Boyer-Moore Voting Algorithm",
#     # "Repeat & Missing Number",
#     # "Merge 2 Sorted Arrays Without Extra Space",
#     # "Single Number",
#     # "Stock Buy & Sell",
#     # "Kadane's Algorithm",
#     # "Pow(x, n)",
#     # "Container With Most Water",
#     # "Sort Array of 0s, 1s & 2s",
#     # "3Sum",
#     # "4Sum",
#     # "Search a 2D Matrix",
#     # "Next Permutation",
#     # "Merge Overlapping Intervals",
#     # "Longest Substring Without Repeating Characters",
#     # "Set Matrix Zeroes",
#     # "Word Search",
#     # "Product of Array Except Itself",
#     # "Subarray Sum Equals K",
#     # "Find Duplicate",
#     # "Count Inversions",
#     # "Trapping Rainwater",
#     # "Sliding window maximum",
#     # "Reverse pairs",
#     # "Largest rectangle in a histogram",
#     "Search in rotated sorted",
#     "Peak index in mountain array",
#     "Single element in sorted array",
#     "Allocate Minimum Pages",
#     "Painter’s Partition"
# ]


# def ask_random_question():
#     question = random.choice(questions)
#     print("\n🤔 Your Random Question:\n")
#     print(f"👉 {question}")

# if __name__ == "__main__":
#     while True:
#         input("\nPress Enter to get a random question (or type 'q' to quit): ")
#         if input == "q":
#             break
#         ask_random_question()




import random
import time

# Your set of questions
questions = [
    
#    "Majority Element Boyer-Moore Voting Algorithm",
#     "Repeat & Missing Number",
#     "Merge 2 Sorted Arrays Without Extra Space",
#     "Single Number",
#     "Stock Buy & Sell",
#     "Kadane's Algorithm maximum-subarray",
#     "Pow(x, n)",
#     "Container With Most Water",
#     "Sort Array of 0s, 1s & 2s",
#     "3Sum",
#     "4Sum",
#     "Search a 2D Matrix",
#     "Next Permutation",
#     "Merge Overlapping Intervals",
#     "Longest Substring Without Repeating Characters",
#     "Set Matrix Zeroes",
#     "Word Search",
#     "Product of Array Except Itself",
#     "Subarray Sum Equals K",
#     "Find Duplicate",
#     "Count Inversions",
#     "Trapping Rainwater",
#     "Sliding window maximum",
#     "Reverse pairs",
#     "Largest rectangle in a histogram",

    # "Search in rotated sorted",
    # "Peak index in mountain array",
    # "Single element in sorted array",
    # "Allocate Minimum Pages (Book Allocation)",
    # "Painter’s Partition",
    # "Aggressive cows",
    # "Median of 2 Sorted Arrays",
    # "first and last Occurance in sorted array",

    "Valid Palindrome"
    "Longest Common Prefix", 
    "Valid Anagram", 
    "Reverse Words in String", 
    "Remove All Occurrences of String", 
    "Permutation in String", 
    "String Compression", 
    "Group Anagrams", 
    "Minimum Window Substring",
    "Kmp Algorithm",
    "Robin Karp",
    
]

def run_question_loop(questions_list):
    shown_questions = set()

    while True:
        remaining_questions = [q for q in questions_list if q not in shown_questions]

        if not remaining_questions:
            print("\n✅ All questions have been shown.")
            restart = input("🔁 Do you want to restart? (yes/no): ").strip().lower()
            if restart in ['yes', 'y']:
                shown_questions.clear()
                continue
            else:
                print("👋 Exiting.")
                break

        # Pick and show a random question
        question = random.choice(remaining_questions)
        print("\n❓ Question:", question)
        shown_questions.add(question)

        input("👉 Press Enter for next question...")

# Run it
run_question_loop(questions)
