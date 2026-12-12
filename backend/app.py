"""Flask REST API server for the Superstore Sales & Profit Analytics platform."""

import sys
from pathlib import Path
from typing import Any

from flask import Flask, jsonify, request
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from analysis.category_analysis import analyze_by_category, analyze_by_sub_category
from analysis.discount_analysis import (
    analyze_by_discount_rate,
    analyze_by_discount_tier,
    analyze_discount_by_category,
)
from analysis.regional_analysis import (
    analyze_by_region,
    analyze_by_state,
    analyze_top_bottom_cities,
    analyze_top_bottom_states,
)
from analysis.sales_profit_analysis import (
    analyze_profit_status,
    analyze_sales_tiers,
    compute_correlations,
    compute_kpis,
)
from analysis.segment_shipping_analysis import (
    analyze_by_quantity,
    analyze_by_segment,
    analyze_by_ship_mode,
    analyze_loss_hotspots,
)
from analysis.summary_generator import generate_full_analysis_summary, get_filter_options
from config import CLEANED_DATA_PATH, FILTERABLE_COLUMNS, FLASK_DEBUG, FLASK_HOST, FLASK_PORT
from preprocessing.data_loader import load_cleaned_dataset
from preprocessing.pipeline import run_preprocessing_pipeline
from utils.helpers import DataValidationError, apply_filters, error_response, to_native


def create_app(data_path: Path = CLEANED_DATA_PATH) -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config["DATA_PATH"] = Path(data_path)

    def get_filtered_dataframe() -> pd.DataFrame:
        target_path = Path(app.config["DATA_PATH"])
        if not target_path.exists():
            run_preprocessing_pipeline(cleaned_path=target_path)
        df = load_cleaned_dataset(target_path)
        filters = {col: request.args.get(col) for col in FILTERABLE_COLUMNS if col in request.args}
        return apply_filters(df, filters, FILTERABLE_COLUMNS)

    def success_payload(data: Any, filtered_rows: int) -> dict[str, Any]:
        return to_native({
            "status": "success",
            "filtered_rows": filtered_rows,
            "data": data,
        })

    @app.after_request
    def add_cors_headers(response):
        response.headers["Access-Control-Allow-Origin"] = "*"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type,Authorization"
        response.headers["Access-Control-Allow-Methods"] = "GET,POST,OPTIONS"
        return response

    @app.errorhandler(DataValidationError)
    def handle_validation_error(err: DataValidationError):
        payload, code = error_response(str(err), status_code=400)
        return jsonify(payload), code

    @app.errorhandler(FileNotFoundError)
    def handle_not_found_file(err: FileNotFoundError):
        payload, code = error_response(str(err), status_code=404)
        return jsonify(payload), code

    @app.errorhandler(404)
    def handle_not_found(_err):
        payload, code = error_response("Requested API endpoint was not found.", status_code=404)
        return jsonify(payload), code

    @app.errorhandler(Exception)
    def handle_unexpected_error(err: Exception):
        payload, code = error_response("Internal server error.", status_code=500, details=str(err))
        return jsonify(payload), code

    @app.route("/api/health", methods=["GET"])
    def health_check():
        target_path = Path(app.config["DATA_PATH"])
        if not target_path.exists():
            run_preprocessing_pipeline(cleaned_path=target_path)
        df = load_cleaned_dataset(target_path)
        return jsonify(to_native({
            "status": "ok",
            "dataset_loaded": True,
            "rows": int(len(df)),
            "columns": int(df.shape[1]),
        }))

    @app.route("/api/filters", methods=["GET"])
    def filter_options():
        target_path = Path(app.config["DATA_PATH"])
        if not target_path.exists():
            run_preprocessing_pipeline(cleaned_path=target_path)
        df = load_cleaned_dataset(target_path)
        return jsonify(success_payload(get_filter_options(df), filtered_rows=len(df)))

    @app.route("/api/kpis", methods=["GET"])
    def kpis():
        df = get_filtered_dataframe()
        return jsonify(success_payload(compute_kpis(df), filtered_rows=len(df)))

    @app.route("/api/analysis/overview", methods=["GET"])
    def analysis_overview():
        df = get_filtered_dataframe()
        return jsonify(success_payload(generate_full_analysis_summary(df), filtered_rows=len(df)))

    @app.route("/api/analysis/category", methods=["GET"])
    def analysis_category():
        df = get_filtered_dataframe()
        data = {
            "categories": analyze_by_category(df),
            "sub_categories": analyze_by_sub_category(df),
        }
        return jsonify(success_payload(data, filtered_rows=len(df)))

    @app.route("/api/analysis/discount", methods=["GET"])
    def analysis_discount():
        df = get_filtered_dataframe()
        data = {
            "discount_tiers": analyze_by_discount_tier(df),
            "discount_rates": analyze_by_discount_rate(df),
            "discount_by_category": analyze_discount_by_category(df),
            "correlations": compute_correlations(df),
        }
        return jsonify(success_payload(data, filtered_rows=len(df)))

    @app.route("/api/analysis/region", methods=["GET"])
    def analysis_region():
        df = get_filtered_dataframe()
        data = {
            "regions": analyze_by_region(df),
            "states": analyze_by_state(df),
            "state_highlights": analyze_top_bottom_states(df, limit=10),
            "city_highlights": analyze_top_bottom_cities(df, limit=10),
        }
        return jsonify(success_payload(data, filtered_rows=len(df)))

    @app.route("/api/analysis/segment-shipping", methods=["GET"])
    def analysis_segment_shipping():
        df = get_filtered_dataframe()
        data = {
            "segments": analyze_by_segment(df),
            "ship_modes": analyze_by_ship_mode(df),
            "quantities": analyze_by_quantity(df),
            "profit_status": analyze_profit_status(df),
            "sales_tiers": analyze_sales_tiers(df),
            "loss_hotspots": analyze_loss_hotspots(df, limit=15),
        }
        return jsonify(success_payload(data, filtered_rows=len(df)))

    @app.route("/api/analysis/transactions", methods=["GET"])
    def analysis_transactions():
        df = get_filtered_dataframe()
        try:
            limit = int(request.args.get("limit", 25))
        except ValueError as exc:
            raise DataValidationError("'limit' must be an integer.") from exc

        if limit < 1 or limit > 200:
            raise DataValidationError("'limit' must be between 1 and 200.")

        sort_by = request.args.get("sort_by", "profit")
        if sort_by not in df.columns:
            raise DataValidationError(f"Invalid sort_by column: '{sort_by}'.")

        ascending = request.args.get("order", "asc").lower() == "asc"
        records = df.sort_values(by=sort_by, ascending=ascending).head(limit).to_dict(orient="records")
        return jsonify(success_payload(records, filtered_rows=len(df)))

    @app.route("/api/preprocess", methods=["POST"])
    def trigger_preprocessing():
        summary = run_preprocessing_pipeline(cleaned_path=Path(app.config["DATA_PATH"]))
        generate_full_analysis_summary(
            load_cleaned_dataset(Path(app.config["DATA_PATH"])),
            save_report=True,
        )
        return jsonify({"status": "success", "data": summary})

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host=FLASK_HOST, port=FLASK_PORT, debug=FLASK_DEBUG)

