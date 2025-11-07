def up_check(books, counts, book_title, new_count):
    for i in range(len(books)):
        if books[i] == book_title:
            counts[i] = new_count
            return True
    return False


def remove_unp(books, counts, min_checkouts):
    for i in range(len(counts) - 1, -1, -1):
        if counts[i] < min_checkouts:
            del books[i]
            del counts[i]


def categorize_b(books, counts, popular_threshold):
    popular_books = []
    regular_books = []

    for i in range(len(books)):
        if counts[i] >= popular_threshold:
            popular_books.append(books[i])
        else:
            regular_books.append(books[i])

    return popular_books, regular_books


def analyze_s(initial_books, initial_counts, book_to_update, unpopular_threshold, popular_threshold):
    books = initial_books.copy()
    counts = initial_counts.copy()

    up_check(books, counts, book_to_update[0], book_to_update[1])

    remove_unp(books, counts, unpopular_threshold)

    popular_books, regular_books = categorize_b(books, counts, popular_threshold)
    return popular_books, regular_books


books = ["Moby Dick", "1984", "Dune", "War and Peace"]
counts = [15, 130, 95, 25]
update_info = ["Moby Dick", 20]
unpopular_min = 22
popular_min = 100

popular, regular = analyze_s(books, counts, update_info, unpopular_min, popular_min)
print("Popular:", popular)
print("Regular:", regular)

