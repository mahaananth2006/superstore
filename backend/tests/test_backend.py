"""Unit and API integration tests for the Superstore Sales & Profit backend."""

import sys
from pathlib import Path
import pytest

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from analysis.summary_generator import generate_full_analysis_summary
from app import create_app
from config import CLEANED_DATA_PATH
from preprocessing.data_loader import load_cleaned_dataset
from preprocessing.pipeline import run_preprocessing_pipeline


@pytest.fixture(scope="module")
def client():
    """Provide a Flask test client using the cleaned dataset."""
    app = create_app(CLEANED_DATA_PATH)
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_preprocessing_pipeline_runs_cleanly(tmp_path):
    """Verify full preprocessing pipeline generates valid outputs and reconciliation."""
    cleaned_out = tmp_path / "cleaned.csv"
    report_out = tmp_path / "prep_report.json"
    summary = run_preprocessing_pipeline(cleaned_path=cleaned_out, report_path=report_out)

    assert summary["status"] == "success"
    assert summary["validation"]["total_nulls_after"] == 0
    assert summary["validation"]["duplicates_after"] == 0
    assert summary["validation"]["postal_code_lengths_after"] == {"5": 9977}
    assert summary["reconciliation"]["raw_rows"] == 9994
    assert summary["reconciliation"]["cleaned_rows"] == 9977
    assert cleaned_out.exists()
    assert report_out.exists()


def test_analysis_summary_totals():
    """Verify analytical KPI calculations reconcile with the cleaned dataset."""
    df = load_cleaned_dataset(CLEANED_DATA_PATH)
    summary = generate_full_analysis_summary(df)
    kpis = summary["kpis"]

    assert kpis["total_transactions"] == 9977
    assert kpis["total_sales"] == pytest.approx(2296195.59, abs=0.05)
    assert kpis["total_profit"] == pytest.approx(286241.42, abs=0.05)
    assert kpis["profit_margin_pct"] == pytest.approx(12.47, abs=0.05)
    assert len(summary["categories"]) == 3
    assert len(summary["sub_categories"]) == 17
    assert len(summary["regions"]) == 4


def test_health_and_filters_endpoints(client):
    """Verify /api/health and /api/filters return expected structure."""
    health = client.get("/api/health")
    assert health.status_code == 200
    health_json = health.get_json()
    assert health_json["status"] == "ok"
    assert health_json["rows"] == 9977

    filters_resp = client.get("/api/filters")
    assert filters_resp.status_code == 200
    opts = filters_resp.get_json()["data"]
    assert opts["regions"] == ["Central", "East", "South", "West"]
    assert opts["categories"] == ["Furniture", "Office Supplies", "Technology"]


def test_kpis_and_dynamic_filtering(client):
    """Verify /api/kpis responds dynamically to query filters."""
    unfiltered = client.get("/api/kpis").get_json()
    filtered = client.get("/api/kpis?region=West&category=Technology").get_json()

    assert unfiltered["filtered_rows"] == 9977
    assert 0 < filtered["filtered_rows"] < unfiltered["filtered_rows"]
    assert filtered["data"]["total_sales"] < unfiltered["data"]["total_sales"]


def test_all_analysis_endpoints(client):
    """Verify overview, category, discount, region, segment-shipping, and transactions endpoints."""
    for route in (
        "/api/analysis/overview",
        "/api/analysis/category",
        "/api/analysis/discount",
        "/api/analysis/region",
        "/api/analysis/segment-shipping",
        "/api/analysis/transactions?limit=5&sort_by=profit&order=asc",
    ):
        resp = client.get(route)
        assert resp.status_code == 200, f"Failed route: {route}"
        body = resp.get_json()
        assert body["status"] == "success"


def test_error_handling_endpoints(client):
    """Verify 400 and 404 error payloads are structured JSON."""
    bad_limit = client.get("/api/analysis/transactions?limit=999")
    assert bad_limit.status_code == 400
    assert bad_limit.get_json()["status"] == "error"

    bad_sort = client.get("/api/analysis/transactions?sort_by=nonexistent")
    assert bad_sort.status_code == 400
    assert bad_sort.get_json()["status"] == "error"

    missing_route = client.get("/api/does-not-exist")
    assert missing_route.status_code == 404
    assert missing_route.get_json()["status"] == "error"
