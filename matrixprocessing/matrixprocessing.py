
def read_matrix(matrix_name):
    """Зчитує матрицю та повертає її."""
    print(f"Enter size of {matrix_name}:")
    row_count, column_count = map(int, input("> ").split())

    print(f"Enter {matrix_name}:")
    matrix = []

    for _ in range(row_count):
        row = list(map(float, input("> ").split()))
        matrix.append(row)

    return matrix


def add_matrices(matrix_a, matrix_b):
    """Додає дві матриці однакового розміру."""
    result_matrix = []

    for row_index in range(len(matrix_a)):
        result_row = []

        for column_index in range(len(matrix_a[row_index])):
            element_sum = (
                matrix_a[row_index][column_index]
                + matrix_b[row_index][column_index]
            )

            result_row.append(element_sum)

        result_matrix.append(result_row)

    return result_matrix


def multiply_matrix_by_constant(matrix, constant):
    """Множить кожен елемент матриці на константу."""
    result_matrix = []

    for row in matrix:
        result_row = []

        for element in row:
            result_row.append(element * constant)

        result_matrix.append(result_row)

    return result_matrix


def multiply_matrices(matrix_a, matrix_b):
    """Множить дві сумісні матриці."""
    result_matrix = []

    for row_index in range(len(matrix_a)):
        result_row = []

        for column_index in range(len(matrix_b[0])):
            element_sum = 0.0

            for common_index in range(len(matrix_b)):
                element_sum += (
                    matrix_a[row_index][common_index]
                    * matrix_b[common_index][column_index]
                )

            result_row.append(element_sum)

        result_matrix.append(result_row)

    return result_matrix


def format_number(value):
    """Форматує число для виведення без зайвих нулів."""
    return f"{value:.15g}"


def print_matrix(matrix):
    """Виводить матрицю на екран."""
    for row in matrix:
        formatted_row = [format_number(element) for element in row]
        print(*formatted_row)


def main():
    while True:
        print("1. Add matrices")
        print("2. Multiply matrix by a constant")
        print("3. Multiply matrices")
        print("0. Exit")

        choice = input("Your choice: > ").strip()

        if choice == "0":
            break

        elif choice == "1":
            matrix_a = read_matrix("first matrix")
            matrix_b = read_matrix("second matrix")

            if (
                len(matrix_a) != len(matrix_b)
                or len(matrix_a[0]) != len(matrix_b[0])
            ):
                print("The operation cannot be performed.")
            else:
                result_matrix = add_matrices(matrix_a, matrix_b)

                print("The result is:")
                print_matrix(result_matrix)

        elif choice == "2":
            matrix = read_matrix("matrix")

            constant = float(input("Enter constant: > "))

            result_matrix = multiply_matrix_by_constant(
                matrix,
                constant
            )

            print("The result is:")
            print_matrix(result_matrix)

        elif choice == "3":
            matrix_a = read_matrix("first matrix")
            matrix_b = read_matrix("second matrix")

            if len(matrix_a[0]) != len(matrix_b):
                print("The operation cannot be performed.")
            else:
                result_matrix = multiply_matrices(matrix_a, matrix_b)

                print("The result is:")
                print_matrix(result_matrix)

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
