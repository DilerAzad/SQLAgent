from app.services.db_service import run_sql_query


def test_query():

    result = run_sql_query("SELECT * FROM sales")

    assert len(result) > 0
