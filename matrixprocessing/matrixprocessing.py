
def read_matrix():
    """Зчитує матрицю та повертає її розміри."""
    row_count, column_count = map(int, input().split())

    matrix = []

    for _ in range(row_count):
        row = list(map(int, input().split()))
        matrix.append(row)

    return matrix, row_count, column_count


def add_matrices(matrix_a, matrix_b):
    """Повертає суму двох матриць."""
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
    """Повертає матрицю, помножену на константу."""
    result_matrix = []

    for row in matrix:
        result_row = []

        for element in row:
            result_row.append(element * constant)

        result_matrix.append(result_row)

    return result_matrix


def main():
    matrix, _, _ = read_matrix()
    constant = int(input())

    result_matrix = multiply_matrix_by_constant(matrix, constant)

    for row in result_matrix:
        print(*row)


if __name__ == "__main__":
    main()
