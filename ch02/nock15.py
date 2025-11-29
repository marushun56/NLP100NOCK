def split_file_by_lines(input_file, N):
    with open(input_file, 'r') as f:
        lines = f.readlines()

    total_lines = len(lines)
    chunk_size = (total_lines + N - 1) // N  # 切り上げ

    for i in range(N):
        start = i * chunk_size
        end = min((i + 1) * chunk_size, total_lines)
        with open(f'split_{i+1:02}.txt', 'w') as out_file:
            out_file.writelines(lines[start:end])


split_file_by_lines('popular-names.txt', 10)
