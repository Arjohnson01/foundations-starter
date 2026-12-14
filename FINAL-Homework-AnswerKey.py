# Avery Johnson
# CSC110 - Foundations
# Homework Grade Analyzer - Example Solution

homework_scores = [82, 91, 67, 88, 73, 95, 61]

def calculate_average(scores):
    """Return the average of all scores in the list."""

    total = 0

    for score in scores:
        total += score

    return total / len(scores)


def find_highest_score(scores):
    """Return the highest score in the list using a while loop."""

    highest = scores[0]
    index = 1

    while index < len(scores):
        if scores[index] > highest:
            highest = scores[index]

        index += 1

    return highest


def count_passing_scores(scores):
    """Return the number of scores greater than 75."""

    count = 0

    for score in scores:
        if score > 75:
            count += 1

    return count


def main():
    """Run the homework grade analyzer."""

    average = calculate_average(homework_scores)
    highest = find_highest_score(homework_scores)
    passing = count_passing_scores(homework_scores)

    print("Average Score:", round(average, 2))
    print("Highest Score:", highest)
    print("Passing Scores:", passing)


if __name__ == "__main__":
    main()
