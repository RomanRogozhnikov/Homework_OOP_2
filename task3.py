import os

def merge_files(input_files, output_file='result.txt'):

    files_info = []
    for filename in input_files:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            files_info.append({
                'name': filename,
                'line_count': len(lines),
                'content': lines
            })

    files_info.sort(key=lambda x: x['line_count'])

    with open(output_file, 'w', encoding='utf-8') as f:
        for file_info in files_info:
            f.write(f"{file_info['name']}\n")
            f.write(f"{file_info['line_count']}\n")
            f.writelines(file_info['content'])
            if file_info != files_info[-1]:
                f.write('\n')



if __name__ == '__main__':

    files_to_merge = ['files/1.txt', 'files/2.txt']

    for filename in files_to_merge:
        if not os.path.exists(filename):
            raise FileNotFoundError(f"Файл {filename} не найден!")


    merge_files(files_to_merge)

    print("Файлы успешно объединены в result.txt")