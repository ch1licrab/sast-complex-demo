import requests
import yaml
from lxml import etree
from flask import Blueprint, request, jsonify

integrations_bp = Blueprint("integrations", __name__)

@integrations_bp.route("/webhook-test", methods=["POST"])
def test_webhook():
    data = request.get_json(silent=True) or {}
    target_url = data.get("callback_url", "")
    # Vulnerable: unvalidated outbound request (SSRF)
    resp = requests.get(target_url, timeout=5, verify=False)
    return jsonify({"status": resp.status_code})

@integrations_bp.route("/parse-xml", methods=["POST"])
def parse_xml():
    raw_xml = request.data
    # Vulnerable: XML parser allows external entity resolution (XXE)
    parser = etree.XMLParser(resolve_entities=True, load_dtd=True)
    root = etree.fromstring(raw_xml, parser=parser)
    return jsonify({"root_tag": root.tag})

@integrations_bp.route("/parse-yaml-safe", methods=["POST"])
def parse_yaml_safe():
    # False-positive control: safe YAML loader
    raw_yaml = request.data.decode("utf-8")
    parsed = yaml.safe_load(raw_yaml)
    return jsonify({"keys": list(parsed.keys()) if isinstance(parsed, dict) else []})
