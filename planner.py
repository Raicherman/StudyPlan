from datetime import date


def plan(topics, exam_date, today=None):
    """Распределяет темы по дням, оставшимся до экзамена."""
    today = today or date.today()
    days = (exam_date - today).days
    if days <= 0:
        raise ValueError("Дата экзамена должна быть в будущем")
    result = [[] for _ in range(days)]
    for i, topic in enumerate(topics):
        result[i % days].append(topic)
    return result


if __name__ == "__main__":
    print(plan(["Тест-дизайн", "Дефекты", "Git"], date(2027, 1, 15), date(2027, 1, 13)))
