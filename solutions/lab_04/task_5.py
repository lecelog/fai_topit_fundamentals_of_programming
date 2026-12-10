from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime

from task_4 import Submission, Student, Course


@dataclass
class CourseEvent(ABC):
    """Абстрактное событие журнала."""

    created_at: datetime = field(default_factory=datetime.now, init=False)

    @property
    @abstractmethod
    def student_id(self) -> str:
        """Идентификатор студента, к которому относится событие."""

    @abstractmethod
    def describe(self) -> str:
        """Текстовое описание события."""


@dataclass
class SubmissionEvent(CourseEvent):
    """Сдача лабораторной работы."""

    _student_id: str
    laboratory_id: str
    attempt: int
    score: float

    @property
    def student_id(self) -> str:
        return self._student_id

    def describe(self) -> str:
        return (f"[{self.created_at:%H:%M}] {self.student_id} сдал {self.laboratory_id} "
                f"(попытка {self.attempt}): {self.score:.1f}")


@dataclass
class AttendanceEvent(CourseEvent):
    """Посещение занятия."""

    _student_id: str
    lesson: str
    present: bool = True

    @property
    def student_id(self) -> str:
        return self._student_id

    def describe(self) -> str:
        status = "присутствовал" if self.present else "отсутствовал"
        return f"[{self.created_at:%H:%M}] {self.student_id} {status} на {self.lesson}"


@dataclass
class CommentEvent(CourseEvent):
    """Текстовая обратная связь."""

    _student_id: str
    text: str

    @property
    def student_id(self) -> str:
        return self._student_id

    def describe(self) -> str:
        return f"[{self.created_at:%H:%M}] {self.student_id}: «{self.text}»"


@dataclass
class DeadlineEvent(CourseEvent):
    """Дедлайн по лабораторной."""

    _student_id: str
    laboratory_id: str
    deadline: datetime

    @property
    def student_id(self) -> str:
        return self._student_id

    def describe(self) -> str:
        return (f"[{self.created_at:%H:%M}] {self.student_id}: дедлайн "
                f"{self.laboratory_id} до {self.deadline:%d.%m %H:%M}")


# ============================================================
# Журнал
# ============================================================

@dataclass
class CourseJournal:
    """Журнал событий курса в порядке добавления."""

    def __post_init__(self) -> None:
        self._events: list[CourseEvent] = []

    def add(self, event: CourseEvent) -> None:
        """Добавляет событие в конец журнала."""
        self._events.append(event)

    def __len__(self) -> int:
        return len(self._events)

    def __iter__(self):
        return iter(self._events)

    def __getitem__(self, index):
        """Доступ по индексу или срезу."""
        return self._events[index]

    def events_for_student(self, student_id: str):
        """Генератор событий указанного студента."""
        for event in self._events:
            if event.student_id == student_id:
                yield event

    def events_by_type(self, event_type: type):
        """Генератор событий указанного типа."""
        for event in self._events:
            if isinstance(event, event_type):
                yield event

    def summary(self) -> dict:
        """Агрегированные данные без раскрытия внутреннего списка."""
        counts: dict[str, int] = {}
        scores: list[float] = []
        for event in self._events:
            name = type(event).__name__
            counts[name] = counts.get(name, 0) + 1
            if isinstance(event, SubmissionEvent):
                scores.append(event.score)
        return {
            "total": len(self._events),
            "by_type": counts,
            "submissions": len(scores),
            "average_score": sum(scores) / len(scores) if scores else 0.0,
        }

    def __str__(self) -> str:
        return f"Журнал курса: {len(self)} событий"

    def __repr__(self) -> str:
        return f"CourseJournal(events={len(self)})"


# ============================================================
# Полиморфная обработка
# ============================================================

def render_timeline(events) -> str:
    """Формирует временную шкалу, вызывая describe() у каждого события."""
    return "\n".join(event.describe() for event in events)


# ============================================================
# Пользовательский протокол
# ============================================================

class ScoreView:
    """Ленивый обход результатов сдач (score) из журнала."""

    def __init__(self, journal: CourseJournal):
        self._journal = journal

    def __iter__(self):
        for event in self._journal:
            if isinstance(event, SubmissionEvent):
                yield event.score


class FilteredJournalView:
    """Лениво выдаёт только события, удовлетворяющие предикату."""

    def __init__(self, journal: CourseJournal, predicate):
        self._journal = journal
        self._predicate = predicate

    def __iter__(self):
        for event in self._journal:
            if self._predicate(event):
                yield event


# ============================================================
# Демонстрация
# ============================================================

if __name__ == "__main__":
    journal = CourseJournal()

    journal.add(SubmissionEvent("s1", "lab1", 1, 60.0))
    journal.add(AttendanceEvent("s1", "Лекция 1", True))
    journal.add(SubmissionEvent("s1", "lab1", 2, 85.0))
    journal.add(CommentEvent("s1", "Хороший прогресс"))
    journal.add(SubmissionEvent("s2", "lab1", 1, 90.0))
    journal.add(AttendanceEvent("s2", "Лекция 1", False))
    journal.add(SubmissionEvent("s2", "lab2", 1, 75.0))
    journal.add(CommentEvent("s2", "Нужно больше практики"))
    journal.add(SubmissionEvent("s3", "lab1", 1, 100.0))
    journal.add(AttendanceEvent("s3", "Лекция 1", True))
    journal.add(CommentEvent("s3", "Отлично"))
    journal.add(DeadlineEvent("s3", "lab2", datetime(2025, 1, 15, 23, 59)))

    print("len journal:", len(journal))

    print("\nвызов describe:")
    for e in journal:
        print(e.describe())

    print("\nиндексация и срезы")
    print(journal[0].describe())
    print([e.describe() for e in journal[2:5]])

    print("\nсобытия студента:")
    print([e.describe() for e in journal.events_for_student("s1")])

    print("\nсобытия типа AttendanceEvent:")
    print([e.describe() for e in journal.events_by_type(AttendanceEvent)])

    print("\nвременная шкала")
    print(render_timeline(journal))

    print("\nsummary")
    print(journal.summary())

    print("\nScoreView")
    scores = ScoreView(journal)
    print("первый обход:", list(scores))
    print("повторный обход:", list(scores))

    # практическое расширение
    def is_attendance(event) -> bool:
        return isinstance(event, AttendanceEvent)

    view_func = FilteredJournalView(journal, is_attendance)
    view_lambda = FilteredJournalView(
        journal, lambda e: isinstance(e, SubmissionEvent) and e.score >= 90
    )

    print("\nфильтр: посещения (функция)")
    print([e.describe() for e in view_func])

    print("\nфильтр: сдачи >= 90 (lambda)")
    print([e.describe() for e in view_lambda])

    print("\nповторный обход view_lambda")
    print([e.describe() for e in view_lambda])