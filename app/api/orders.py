from flask import Blueprint, request, jsonify, render_template_string
from app.services.order_service import OrderService
from app.services.auth_service import extract_claims_unverified, extract_claims_verified

orders_bp = Blueprint("orders", __name__)
service = OrderService()

@orders_bp.route("/search", methods=["GET"])
def search_orders():
    customer = request.args.get("customer", "")
    sort_by = request.args.get("sort", "id")
    results = service.search_customer_orders(customer, sort_by)
    return jsonify({"orders": results})

@orders_bp.route("/verified-search", methods=["GET"])
def verified_search():
    token = request.headers.get("Authorization", "").replace("Bearer ", "")
    claims = extract_claims_verified(token)
    results = service.lookup_verified_orders(claims.get("sub", ""))
    return jsonify({"orders": results})

@orders_bp.route("/export", methods=["POST"])
def export_order():
    payload = request.get_json(silent=True) or {}
    invoice_id = payload.get("invoice_id", "")
    output_path = service.export_invoice_pdf(invoice_id)
    return jsonify({"exported": output_path})

@orders_bp.route("/receipt-preview", methods=["GET"])
def receipt_preview():
    note = request.args.get("note", "")
    html = f"<div class='receipt'>Customer Note: {note}</div>"
    return render_template_string(html)

@orders_bp.route("/profile-debug", methods=["GET"])
def profile_debug():
    token = request.headers.get("X-Session-Token", "")
    claims = extract_claims_unverified(token)
    return jsonify({"claims": claims})
