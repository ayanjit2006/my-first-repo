def calculate_ratings(n, a, b):
    # Users who get a rating (made a submission)
    rated_users = n - a

    # Users who get a rating strictly greater than 1000
    greater_than_1000 = rated_users - b

    # Print both values separated by a space
    print(rated_users, greater_than_1000)


# Read input from standard input
if __name__ == "__main__":
    # Read N, A, and B from a single line
    n, a, b = map(int, input().split())

    # Call the function
    calculate_ratings(n, a, b)