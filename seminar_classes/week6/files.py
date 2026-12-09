import csv

# 1. Data to save (a list of lists)
students_data = [
    ['Name', 'Course', 'Grade'],
    ['Alice', 'Python', 9.5],
    ['Bob', 'Data Science', 8.0],
    ['Charlie', 'Web Dev', 7.5],
]

# 2. CREATE AND WRITE to the file ('w' = write)
with open('students.csv', mode='w', newline='', encoding='utf-8') as file:
  writer = csv.writer(file)
  writer.writerows(students_data)

print('File saved successfully!\n')

# 3. READ the file we just created ('r' = read)
print('Reading file content:')
with open('students.csv', mode='r', encoding='utf-8') as file:
  reader = csv.reader(file)
  for row in reader:
    print(row)
