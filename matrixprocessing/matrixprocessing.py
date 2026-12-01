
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


def main():
    matrix_a, rows_a, columns_a = read_matrix()
    matrix_b, rows_b, columns_b = read_matrix()

    if rows_a != rows_b or columns_a != columns_b:
        print("ERROR")
        return

    result_matrix = add_matrices(matrix_a, matrix_b)

    for row in result_matrix:
        print(*row)


if __name__ == "__main__":
    main()

