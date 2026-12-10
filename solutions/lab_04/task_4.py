from dataclasses import dataclass


@dataclass
class Submission:
    """Сдача лабораторной работы."""

    student_id: str
    laboratory_id: str
    attempt: int
    score: float
    comment: str = ""

    def __post_init__(self) -> None:
        if not self.student_id:
            raise ValueError("student_id не может быть пустым")
        if not self.laboratory_id:
            raise ValueError("laboratory_id не может быть пустым")
        if self.attempt <= 0:
            raise ValueError("attempt должен быть положительным")
        if not (0 <= self.score <= 100):
            raise ValueError("score должен быть в диапазоне от 0 до 100")


@dataclass
class Student:
    """Студент с идентификатором, именем и списком сдач."""

    student_id: str
    name: str

    def __post_init__(self) -> None:
        self._submissions: list[Submission] = []

    @staticmethod
    def is_valid_id(student_id: str) -> bool:
        """Проверяет корректность идентификатора."""
        return (
            isinstance(student_id, str)
            and 3 <= len(student_id) <= 20
            and student_id.isalnum()
        )

    @classmethod
    def from_full_name(cls, student_id: str, full_name: str) -> "Student":
        """Создаёт студента по полному имени."""
        if not cls.is_valid_id(student_id):
            raise ValueError(f"некорректный student_id: {student_id!r}")
        parts = full_name.split()
        if len(parts) >= 2:
            name = f"{parts[0]} " + " ".join(p[0] + "." for p in parts[1:])
        else:
            name = full_name.strip()
        return cls(student_id=student_id, name=name)

    def add_submission(self, submission: Submission) -> None:
        """Отмечает работу сданной."""
        if submission.student_id != self.student_id:
            raise ValueError("submission относится к другому студенту")
        self._submissions.append(submission)

    @property
    def submissions(self) -> tuple[Submission, ...]:
        """Неизменяемый снимок работ."""
        return tuple(self._submissions)

    @property
    def average_score(self) -> float:
        """Средний балл по всем попыткам."""
        if not self._submissions:
            return 0.0
        return sum(s.score for s in self._submissions) / len(self._submissions)

    def best_score(self, laboratory_id: str) -> float | None:
        """Лучший балл по лабораторной."""
        scores = [s.score for s in self._submissions if s.laboratory_id == laboratory_id]
        return max(scores) if scores else None

    def sorted_submissions(self, by: str = "attempt") -> list[Submission]:
        """Отсортированная копия работ, исходный порядок не меняется."""
        if by == "attempt":
            return sorted(self._submissions, key=lambda s: (s.attempt, s.score))
        if by == "score":
            return sorted(self._submissions, key=lambda s: (s.score, s.attempt))
        raise ValueError("by должен быть 'attempt' или 'score'")

    def __len__(self) -> int:
        """Количество попыток."""
        return len(self._submissions)

    def __iter__(self):
        """Обход работ студента."""
        return iter(self._submissions)

    def __str__(self) -> str:
        """Человекочитаемое представление."""
        return (f"{self.name} ({self.student_id}): {len(self)} попыток, "
                f"средний балл {self.average_score:.2f}")

    def __repr__(self) -> str:
        """Отладочное представление."""
        return (f"Student(student_id={self.student_id!r}, name={self.name!r}, "
                f"submissions={len(self)})")


@dataclass
class Course:
    """Курс: студенты по идентификатору и их работы."""

    title: str

    def __post_init__(self) -> None:
        self._students: dict[str, Student] = {}

    def add_student(self, student: Student) -> None:
        """Добавляет студента."""
        if not Student.is_valid_id(student.student_id):
            raise ValueError(f"некорректный student_id: {student.student_id!r}")
        if student.student_id in self._students:
            raise ValueError(f"студент {student.student_id!r} уже зарегистрирован")
        self._students[student.student_id] = student

    def get_student(self, student_id: str) -> Student:
        """Возвращает студента по id."""
        if student_id not in self._students:
            raise KeyError(f"студент {student_id!r} не найден")
        return self._students[student_id]

    def submit(self, submission: Submission) -> None:
        """Прикрепляет сдачу к студенту."""
        if submission.student_id not in self._students:
            raise KeyError(f"студент {submission.student_id!r} не зарегистрирован")
        self._students[submission.student_id].add_submission(submission)

    def top_students(self, limit: int = 3) -> list[Student]:
        """Топ студентов по среднему баллу."""
        if limit <= 0:
            return []
        return sorted(self._students.values(), key=lambda s: s.average_score, reverse=True)[:limit]

    def __contains__(self, student_id: str) -> bool:
        """Зарегистрирован ли студент."""
        return student_id in self._students

    def __len__(self) -> int:
        """Число зарегистрированных студентов."""
        return len(self._students)

    def __iter__(self):
        """Обход студентов курса."""
        return iter(self._students.values())
    

if __name__ == "__main__":
    anna = Student("s123", "Анна")
    anna.add_submission(Submission("s123", "lab1", 1, 70.0))
    anna.add_submission(Submission("s123", "lab1", 2, 85.0))
    course = Course("Python")
    course.add_student(anna)

    print(f'Anna\'s attempts: {len(anna)}, students: {len(course)}')

    print("Anna's results:", [s.score for s in anna])
    print("Course students:", [st.student_id for st in course])
    it1, it2 = iter(anna), iter(anna)
    print(next(it1).score, next(it2).score)

    print("s123 in course:", "s123" in course, "s999 in course:", "s999" in course)
    print("Сравнение сдач:", Submission("s123", "lab1", 1, 70.0) == Submission("s123", "lab1", 1, 70.0))