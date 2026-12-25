names = []
marks = []

for i in range(10):
    name = input(f"Enter name of student {i + 1}: ")
    mark = float(input(f"Enter marks of {name} (0-100): "))
    if mark < 0 or mark > 100:
        print("Invalid marks. Enter a value from 0 to 100.")
        raise SystemExit
    names.append(name)
    marks.append(mark)

average = sum(marks) / len(marks)
top_mark = max(marks)
lowest_mark = min(marks)

print("\n----- Class Performance Report -----")
print(f"Topper(s): {', '.join(names[i] for i in range(10) if marks[i] == top_mark)} - {top_mark}")
print(f"Lowest scorer(s): {', '.join(names[i] for i in range(10) if marks[i] == lowest_mark)} - {lowest_mark}")
print(f"Class average: {average:.2f}")
print("Students scoring above average:", sum(1 for mark in marks if mark > average))
