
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


def transpose_matrix(matrix, transpose_type):
    """Транспонує матрицю одним із чотирьох способів."""
    row_count = len(matrix)
    column_count = len(matrix[0])

    result_matrix = []

    if transpose_type == "1":
        # Транспонування відносно головної діагоналі.
        for column_index in range(column_count):
            result_row = []

            for row_index in range(row_count):
                result_row.append(matrix[row_index][column_index])

            result_matrix.append(result_row)

    elif transpose_type == "2":
        # Транспонування відносно побічної діагоналі.
        for output_row_index in range(column_count):
            result_row = []

            for output_column_index in range(row_count):
                source_row_index = row_count - 1 - output_column_index
                source_column_index = column_count - 1 - output_row_index

                result_row.append(
                    matrix[source_row_index][source_column_index]
                )

            result_matrix.append(result_row)

    elif transpose_type == "3":
        # Транспонування відносно вертикальної лінії.
        for row in matrix:
            result_matrix.append(row[::-1])

    elif transpose_type == "4":
        # Транспонування відносно горизонтальної лінії.
        result_matrix = [row[:] for row in reversed(matrix)]

    return result_matrix


def format_number(value):
    """Форматує число без зайвих нулів."""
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
        print("4. Transpose matrix")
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

        elif choice == "4":
            print("1. Main diagonal")
            print("2. Side diagonal")
            print("3. Vertical line")
            print("4. Horizontal line")

            transpose_choice = input("Your choice: > ").strip()

            if transpose_choice not in ("1", "2", "3", "4"):
                print("Invalid option. Please try again.")
                continue

            matrix = read_matrix("matrix")

            result_matrix = transpose_matrix(
                matrix,
                transpose_choice
            )

            print("The result is:")
            print_matrix(result_matrix)

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
