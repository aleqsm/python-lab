class FacultyError(Exception):
    pass

class StudentNotFound(FacultyError):
    pass

class SubjectNotAvailable(FacultyError):
    pass

class AlreadyEnrolledError(FacultyError):
    pass

class NotEnrolledError(FacultyError):
    pass

class InvalidGradeError(FacultyError):
    pass

class SemesterTransferError(FacultyError):
    pass

class InvalidSpecialtyError(FacultyError):
    pass


MIN_GRADE = 4   # типо перевод на другой курс с 4 только

SPECIALNOSTI = {
    "РФ": "Радиофизика и информационные технологии",
    "ПИ": "Прикладная информатика",
    "КБ": "Кибербезопасность",
    "ИнтЭЛ": "Интеллектуальная электроника",
}


class Predmet:
    def __init__(self, name, control):
        self.name = name
        self.control = control


class Kafedra:
    def __init__(self, name):
        self.name = name
        self.chitaet = {}     


class Student:
    def __init__(self, student_id, name, spec):
        self.id = student_id
        self.name = name
        self.spec = spec
        self.semester = 1
        self.ocenki = {}       
        self.history = {}    


class Faculty:
    def __init__(self, name):
        self.name = name
        self.specs = []
        self.kafedry = []
        self.predmety = {}     
        self.students = {}
        self.next_id = 1

    def get_student(self, student_id):
        if student_id not in self.students:
            raise StudentNotFound("студента с id " + str(student_id) + " нет")
        return self.students[student_id]

    def find_department(self, predmet_name, spec):
        for kaf in self.kafedry:
            if predmet_name in kaf.chitaet:
                if spec in kaf.chitaet[predmet_name]:
                    return kaf
        return None

    def available_subjects(self, spec):
        result = []
        for kaf in self.kafedry:
            for predmet_name in kaf.chitaet:
                if spec in kaf.chitaet[predmet_name] and predmet_name not in result:
                    result.append(predmet_name)
        return result

    # 1 зачисление
    def enroll_student(self, name, spec):
        if spec not in self.specs:
            raise InvalidSpecialtyError("такой специальности нет")
        student = Student(self.next_id, name, spec)
        self.students[self.next_id] = student
        self.next_id += 1
        return student.id

    # 2 отчисление
    def expel_student(self, student_id):
        self.get_student(student_id)
        del self.students[student_id]

    # 3 запись на дисциплину
    def add_subject(self, student_id, predmet_name):
        student = self.get_student(student_id)
        kaf = self.find_department(predmet_name, student.spec)
        if kaf is None:
            raise SubjectNotAvailable(
                "дисциплина " + predmet_name + " не читается для специальности " + student.spec)
        if predmet_name in student.ocenki:
            raise AlreadyEnrolledError("студент уже записан на " + predmet_name)
        student.ocenki[predmet_name] = None
        return kaf.name

    # 4 удаление с дисциплины
    def remove_subject(self, student_id, predmet_name):
        student = self.get_student(student_id)
        if predmet_name not in student.ocenki:
            raise NotEnrolledError("студент не записан на " + predmet_name)
        if student.ocenki[predmet_name] is not None:
            raise FacultyError("по этой дисциплине уже стоит оценка, убрать нельзя")
        del student.ocenki[predmet_name]

    # 5 выставление оценки
    def set_grade(self, student_id, predmet_name, grade):
        student = self.get_student(student_id)
        if predmet_name not in student.ocenki:
            raise NotEnrolledError("студент не записан на " + predmet_name)
        if grade < 0 or grade > 10:
            raise InvalidGradeError("оценка должна быть от 0 до 10")
        student.ocenki[predmet_name] = grade

    # 6 перевод в следующий семестр
    def next_semester(self, student_id):
        student = self.get_student(student_id)
        if len(student.ocenki) == 0:
            raise SemesterTransferError("студент не записан ни на одну дисциплину")
        for predmet_name in student.ocenki:
            grade = student.ocenki[predmet_name]
            if grade is None:
                raise SemesterTransferError("нет оценки по " + predmet_name)
            if grade < MIN_GRADE:
                raise SemesterTransferError(
                    predmet_name + " не сдан (оценка " + str(grade) + ")")
        student.history[student.semester] = dict(student.ocenki)
        student.ocenki = {}
        student.semester += 1
        return student.semester

    # все оценки студента
    def all_grades(self, student):
        result = []
        for sem in student.history:
            for predmet_name in student.history[sem]:
                result.append((sem, predmet_name, student.history[sem][predmet_name]))
        for predmet_name in student.ocenki:
            result.append((student.semester, predmet_name, student.ocenki[predmet_name]))
        return result

    def average(self, student):
        summa = 0
        kol = 0
        for sem, predmet_name, grade in self.all_grades(student):
            if grade is not None:
                summa += grade
                kol += 1
        if kol == 0:
            return None
        return summa / kol

    def student_report(self, student_id):
        student = self.get_student(student_id)
        filename = "report_student_" + str(student.id) + ".txt"
        f = open(filename, "w", encoding="utf-8")
        f.write("Ведомость успеваемости\n")
        f.write("Студент: " + student.name + " (id " + str(student.id) + ")\n")
        f.write("Специальность: " + SPECIALNOSTI[student.spec] + "\n")
        f.write("Текущий семестр: " + str(student.semester) + "\n\n")
        f.write("Дисциплины:\n")
        grades = self.all_grades(student)
        if len(grades) == 0:
            f.write("  пока нет\n")
        for sem, predmet_name, grade in grades:
            kaf = self.find_department(predmet_name, student.spec)
            if grade is None:
                grade_text = "нет оценки"
            else:
                grade_text = str(grade)
            f.write("  " + str(sem) + " сем. | " + predmet_name + " | " + kaf.name + " | " + grade_text + "\n")
        avg = self.average(student)
        if avg is None:
            f.write("\nСредний балл: нет оценок\n")
        else:
            f.write("\nСредний балл: " + str(round(avg, 2)) + "\n")
        f.close()
        return filename

    def predmet_report(self, predmet_name):
        kaf_predmeta = None
        for kaf in self.kafedry:
            if predmet_name in kaf.chitaet:
                kaf_predmeta = kaf
        if kaf_predmeta is None:
            raise SubjectNotAvailable("такой дисциплины нет ни на одной кафедре")
        izuchili = []
        for student_id in self.students:
            student = self.students[student_id]
            for sem, name, grade in self.all_grades(student):
                if name == predmet_name and grade is not None and grade >= MIN_GRADE:
                    izuchili.append((student.name, grade))
        filename = "report_predmet_" + predmet_name.replace(" ", "_") + ".txt"
        f = open(filename, "w", encoding="utf-8")
        f.write("Ведомость по дисциплине: " + predmet_name + "\n")
        if predmet_name in self.predmety:
            f.write("Форма контроля: " + self.predmety[predmet_name].control + "\n")
        f.write("Кафедра: " + kaf_predmeta.name + "\n\n")
        if len(izuchili) == 0:
            f.write("Пока никто не изучил эту дисциплину\n")
        else:
            f.write("Студенты, изучившие дисциплину:\n")
            summa = 0
            for name, grade in izuchili:
                f.write("  " + name + " - " + str(grade) + "\n")
                summa += grade
            f.write("\nСредний балл: " + str(round(summa / len(izuchili), 2)) + "\n")
        f.close()
        return filename


# данные факультета заранее
def create_faculty():
    faculty = Faculty("Факультет радиофизики и компьютерных технологий")
    faculty.specs = list(SPECIALNOSTI.keys())

    kaf_mat = Kafedra("Кафедра высшей математики и математической физики")
    kaf_mat.chitaet["Математический анализ"] = ["РФ", "ПИ", "КБ", "ИнтЭЛ"]
    kaf_mat.chitaet["Линейная алгебра"] = ["РФ", "ПИ", "КБ", "ИнтЭЛ"]

    kaf_kis = Kafedra("Кафедра информатики и компьютерных систем")
    kaf_kis.chitaet["Программирование"] = ["ПИ", "ИнтЭЛ"]
    kaf_kis.chitaet["Базы данных"] = ["ПИ", "КБ"]

    kaf_kbit = Kafedra("Кафедра кибербезопасности и информационных технологий")
    kaf_kbit.chitaet["Криптография"] = ["КБ"]

    kaf_fiz = Kafedra("Кафедра физики и аэрокосмических технологий")
    kaf_fiz.chitaet["Физика"] = ["РФ", "ИнтЭЛ"]

    faculty.kafedry = [kaf_mat, kaf_kis, kaf_kbit, kaf_fiz]

    faculty.predmety["Математический анализ"] = Predmet("Математический анализ", "экзамен")
    faculty.predmety["Линейная алгебра"] = Predmet("Линейная алгебра", "экзамен")
    faculty.predmety["Программирование"] = Predmet("Программирование", "экзамен")
    faculty.predmety["Базы данных"] = Predmet("Базы данных", "зачёт")
    faculty.predmety["Криптография"] = Predmet("Криптография", "экзамен")
    faculty.predmety["Физика"] = Predmet("Физика", "зачёт")

    # несколько студентов для проверки
    faculty.enroll_student("Иванов Иван", "ПИ")
    faculty.enroll_student("Петров Пётр", "КБ")
    faculty.enroll_student("Сидорова Анна", "РФ")
    return faculty


# менюшка
def student_menu(faculty, student_id):
    student = faculty.get_student(student_id)
    print("студент", student.name, SPECIALNOSTI[student.spec],  student.semester, "семестр")
    while True:
        print("\n1. записать на дисциплину")
        print("2. убрать с дисциплины")
        print("3. поставить оценку")
        print("4. перевести в следующий семестр")
        print("5. ведомость студента в файл")
        print("6. отчислить")
        print("0. назад")
        vibor = input("выбор: ")
        try:
            if vibor == "1":
                print("доступные дисциплины:")
                for p in faculty.available_subjects(student.spec):
                    print("  ", p)
                predmet_name = input("название дисциплины: ")
                kaf_name = faculty.add_subject(student_id, predmet_name)
                print("записан на", predmet_name, "(", kaf_name, ")")
            elif vibor == "2":
                for p in student.ocenki:
                    print("  ", p)
                predmet_name = input("название дисциплины: ")
                faculty.remove_subject(student_id, predmet_name)
                print("студент убран с дисциплины", predmet_name)
            elif vibor == "3":
                for p in student.ocenki:
                    if student.ocenki[p] is None:
                        print("  ", p, "- нет оценки")
                    else:
                        print("  ", p, "-", student.ocenki[p])
                predmet_name = input("название дисциплины: ")
                grade = int(input("оценка (0-10): "))
                faculty.set_grade(student_id, predmet_name, grade)
                print("оценка выставлена")
            elif vibor == "4":
                sem = faculty.next_semester(student_id)
                print("переведён в семестр", sem)
            elif vibor == "5":
                filename = faculty.student_report(student_id)
                print("ведомость сохранена в файл", filename)
            elif vibor == "6":
                faculty.expel_student(student_id)
                print("студент отчислен")
                break
            elif vibor == "0":
                break
            else:
                print("нет такого пункта")
        except FacultyError as e:
            print("ошибка:", e)
        except ValueError:
            print("ошибка: нужно ввести число")


def main():
    faculty = create_faculty()
    while True:
        print( faculty.name)
        print("1. зачислить нового студента")
        print("2. работать со студентом (по id)")
        print("3. ведомость по дисциплине")
        print("0. выход")
        vibor = input("выбор: ")
        try:
            if vibor == "1":
                name = input("фио: ")
                print("специальности:")
                for kod in SPECIALNOSTI:
                    print("  ", kod, "-", SPECIALNOSTI[kod])
                spec = input("код специальности: ")
                student_id = faculty.enroll_student(name, spec)
                print("зачислен, его id:", student_id)
            elif vibor == "2":
                student_id = int(input("id студента: "))
                student_menu(faculty, student_id)
            elif vibor == "3":
                predmet_name = input("название дисциплины: ")
                filename = faculty.predmet_report(predmet_name)
                print("ведомость сохранена в файл", filename)
            elif vibor == "0":
                break
            else:
                print("нет такого пункта")
        except FacultyError as e:
            print("ошибка:", e)
        except ValueError:
            print("ошибка: нужно ввести число")


main()