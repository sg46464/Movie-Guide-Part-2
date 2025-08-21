# Swastika Ghimire
# CIS261011VA001-1256-001
# Week 6 - Movie List Program
# August 18 2025

# Part 1: Create movies.txt file with initial movies
def init_file():
    with open("movies.txt", "w") as f:
        f.write("Cat on a Hot Tin Roof\n")
        f.write("On the Waterfront\n")
        f.write("Monty Python and the Holy Grail\n")

# Part 2: Display heading and menu choices
def display_menu():
    print("The Movie List program\n")
    print("COMMAND MENU")
    print("list - List all movies")
    print("add  - Add a movie")
    print("del  - Delete a movie")
    print("exit - Exit program\n")

# Part 3: Load movies from file into a list
def load_movies():
    movies = []
    with open("movies.txt", "r") as f:
        for line in f:
            movies.append(line.strip())
    return movies

# Write updated movie list back to file
def save_movies(movies):
    with open("movies.txt", "w") as f:
        for movie in movies:
            f.write(movie + "\n")

# Part 4A: Display all movies
def list_movies(movies):
    for i, movie in enumerate(movies, start=1):
        print(f"{i}. {movie}")
    print()

# Part 4B: Add a movie
def add_movie(movies):
    name = input("Movie: ")
    movies.append(name)
    save_movies(movies)
    print(f"{name} was added.\n")

# Part 4C: Delete a movie
def delete_movie(movies):
    try:
        number = int(input("Number: "))
        if number < 1 or number > len(movies):
            print("Invalid movie number.\n")
        else:
            movie = movies.pop(number - 1)
            save_movies(movies)
            print(f"{movie} was deleted.\n")
    except ValueError:
        print("Invalid input. Please enter a number.\n")

# Main program loop
def main():
    init_file()
    movies = load_movies()
    display_menu()

    while True:
        command = input("Command: ").lower()
        if command == "list":
            list_movies(movies)
        elif command == "add":
            add_movie(movies)
            movies = load_movies()
        elif command == "del":
            delete_movie(movies)
            movies = load_movies()
        elif command == "exit":
            print("Bye!")
            break
        else:
            print("Not a valid command. Please try again.\n")

if __name__ == "__main__":
    main()
