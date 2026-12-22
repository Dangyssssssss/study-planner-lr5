import pytest

from app import app, TASKS, filter_tasks, calculate_stats


@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client


def test_filter_all_returns_every_task():
    assert filter_tasks(TASKS, "all") == TASKS


def test_filter_done_returns_only_completed():
    result = filter_tasks(TASKS, "done")
    assert len(result) == 2
    assert all(task["done"] for task in result)


def test_filter_pending_returns_only_open():
    result = filter_tasks(TASKS, "pending")
    assert len(result) == 2
    assert all(not task["done"] for task in result)


def test_calculate_stats():
    assert calculate_stats(TASKS) == {
        "total": 4,
        "completed": 2,
        "pending": 2,
        "progress": 50,
    }


def test_calculate_stats_for_empty_list():
    assert calculate_stats([]) == {
        "total": 0,
        "completed": 0,
        "pending": 0,
        "progress": 0,
    }


def test_home_page_returns_success(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Учебный план".encode("utf-8") in response.data


def test_done_filter_route(client):
    response = client.get("/?status=done")
    assert response.status_code == 200
    assert "Завершить отчёт".encode("utf-8") in response.data
    assert "Подготовить ответы".encode("utf-8") not in response.data


def test_pending_filter_route(client):
    response = client.get("/?status=pending")
    assert response.status_code == 200
    assert "Подготовить ответы".encode("utf-8") in response.data
    assert "Завершить отчёт".encode("utf-8") not in response.data


def test_invalid_status_defaults_to_all(client):
    response = client.get("/?status=unknown")
    assert response.status_code == 200
    assert "Завершить отчёт".encode("utf-8") in response.data
    assert "Подготовить ответы".encode("utf-8") in response.data