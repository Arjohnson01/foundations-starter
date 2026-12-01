# Avery Johnson
# CSC110 - Foundations
# Homework Grade Analyzer

homework_scores = [82, 91, 67, 88, 73, 95, 61]

def main():

    # Task 1: Calculate the Average Score
    """
    Use a for loop to find the total of all scores
    and calculate the average.
    """
    total = 0

    for score in homework_scores:
        total += score

    average = total / len(homework_scores)

    print("Average Score:", round(average, 2))


    # Task 2: Find the Highest Score
    """
    Use a while loop to determine the highest
    score in the list.
    """
    highest_score = homework_scores[0]
    index = 1

    while index < len(homework_scores):
        if homework_scores[index] > highest_score:
            highest_score = homework_scores[index]

        index += 1

    print("Highest Score:", highest_score)


    # Task 3: Count Passing Scores
    """
    Use a for loop to count how many scores
    are greater than 75.
    """
    passing_scores = 0

    for score in homework_scores:
        if score > 75:
            passing_scores += 1
    print("Passing Scores:", passing_scores)
if __name__ == "__main__":
    main()
