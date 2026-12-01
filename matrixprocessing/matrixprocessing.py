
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
        for column_index in range(column_count):
            result_row = []

            for row_index in range(row_count):
                result_row.append(matrix[row_index][column_index])

            result_matrix.append(result_row)

    elif transpose_type == "2":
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
        for row in matrix:
            result_matrix.append(row[::-1])

    elif transpose_type == "4":
        result_matrix = [row[:] for row in reversed(matrix)]

    return result_matrix


def calculate_determinant(matrix):
    """Обчислює визначник квадратної матриці методом Гаусса."""
    row_count = len(matrix)
    working_matrix = [row[:] for row in matrix]

    determinant = 1.0

    for pivot_index in range(row_count):
        pivot_row_index = max(
            range(pivot_index, row_count),
            key=lambda row_index: abs(
                working_matrix[row_index][pivot_index]
            )
        )

        pivot_value = working_matrix[pivot_row_index][pivot_index]

        if abs(pivot_value) < 1e-12:
            return 0.0

        if pivot_row_index != pivot_index:
            working_matrix[pivot_index], working_matrix[pivot_row_index] = (
                working_matrix[pivot_row_index],
                working_matrix[pivot_index]
            )

            determinant *= -1

        pivot_value = working_matrix[pivot_index][pivot_index]
        determinant *= pivot_value

        for row_index in range(pivot_index + 1, row_count):
            multiplier = (
                working_matrix[row_index][pivot_index] / pivot_value
            )

            for column_index in range(pivot_index + 1, row_count):
                working_matrix[row_index][column_index] -= (
                    multiplier * working_matrix[pivot_index][column_index]
                )

            working_matrix[row_index][pivot_index] = 0.0

    return determinant


def calculate_inverse_matrix(matrix):
    """Обчислює обернену матрицю методом Гаусса — Жордана."""
    matrix_size = len(matrix)

    augmented_matrix = []

    for row_index in range(matrix_size):
        identity_row = [
            1.0 if row_index == column_index else 0.0
            for column_index in range(matrix_size)
        ]

        augmented_row = matrix[row_index][:] + identity_row
        augmented_matrix.append(augmented_row)

    for pivot_index in range(matrix_size):
        pivot_row_index = max(
            range(pivot_index, matrix_size),
            key=lambda row_index: abs(
                augmented_matrix[row_index][pivot_index]
            )
        )

        pivot_value = augmented_matrix[pivot_row_index][pivot_index]

        if abs(pivot_value) < 1e-12:
            return None

        if pivot_row_index != pivot_index:
            augmented_matrix[pivot_index], augmented_matrix[pivot_row_index] = (
                augmented_matrix[pivot_row_index],
                augmented_matrix[pivot_index]
            )

        pivot_value = augmented_matrix[pivot_index][pivot_index]

        for column_index in range(2 * matrix_size):
            augmented_matrix[pivot_index][column_index] /= pivot_value

        for row_index in range(matrix_size):
            if row_index == pivot_index:
                continue

            multiplier = augmented_matrix[row_index][pivot_index]

            for column_index in range(2 * matrix_size):
                augmented_matrix[row_index][column_index] -= (
                    multiplier * augmented_matrix[pivot_index][column_index]
                )

            augmented_matrix[row_index][pivot_index] = 0.0

    inverse_matrix = [
        row[matrix_size:]
        for row in augmented_matrix
    ]

    return inverse_matrix


def format_number(value):
    """Форматує число без зайвих нулів."""
    return f"{value:.15g}"


def format_inverse_number(value):
    """Форматує елементи оберненої матриці до двох знаків після коми."""
    sign = -1 if value < 0 else 1
    truncated_value = sign * (int(abs(value) * 100 + 1e-10) / 100)

    return f"{truncated_value:.2f}".rstrip("0").rstrip(".")


def print_matrix(matrix):
    """Виводить матрицю на екран."""
    for row in matrix:
        formatted_row = [format_number(element) for element in row]
        print(*formatted_row)


def print_inverse_matrix(matrix):
    """Виводить обернену матрицю."""
    for row in matrix:
        formatted_row = [
            format_inverse_number(element)
            for element in row
        ]

        print(*formatted_row)


def main():
    while True:
        print("1. Add matrices")
        print("2. Multiply matrix by a constant")
        print("3. Multiply matrices")
        print("4. Transpose matrix")
        print("5. Calculate a determinant")
        print("6. Inverse matrix")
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

        elif choice == "5":
            matrix = read_matrix("matrix")

            if len(matrix) != len(matrix[0]):
                print("The operation cannot be performed.")
            else:
                determinant = calculate_determinant(matrix)

                print("The result is:")
                print(format_number(determinant))

        elif choice == "6":
            matrix = read_matrix("matrix")

            if len(matrix) != len(matrix[0]):
                print("This matrix doesn't have an inverse.")
            else:
                inverse_matrix = calculate_inverse_matrix(matrix)

                if inverse_matrix is None:
                    print("This matrix doesn't have an inverse.")
                else:
                    print("The result is:")
                    print_inverse_matrix(inverse_matrix)

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
