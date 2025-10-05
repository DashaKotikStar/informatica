famils = {"Петров", "Сидоров", "Иванов"}

math_fails = {"Петров", "Сидоров"}
lang_fails = {"Сидоров"}
info_fails = {"Сидоров", "Иванов"}

# 1. Должники по информатике и математике (пересечение!)
print("Должники по информатике и математике:", *math_fails & info_fails)

# 2. Должники по трем предметам
three_subjects = math_fails & lang_fails & info_fails
print("Должники по трем предметам:", *three_subjects)

# 3. Должник по одному предмету
only_math = math_fails - lang_fails - info_fails
only_lang = lang_fails - math_fails - info_fails
only_info = info_fails - math_fails - lang_fails
single_subject = only_math | only_lang | only_info
print("Должник по одному предмету:", *single_subject)

# 4. Сидоров в должниках по матем или русскому?
if 'Сидоров' in math_fails and 'Сидоров' in lang_fails:
    sid_res = "Да, по обоим"
elif 'Сидоров' in math_fails:
    sid_res = "Да, только Математика"
elif 'Сидоров' in lang_fails:
    sid_res = "Да, только Русский"
else:
    sid_res = "Нет"

print("Сидоров в должниках по матем или русскому?", sid_res)