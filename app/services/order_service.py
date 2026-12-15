import subprocess
from app.utils.security import normalize_identifier, strict_alphanumeric
from app.repositories.db import find_orders_unsafe, find_orders_safe

class OrderService:
    def search_customer_orders(self, raw_customer: str, raw_sort: str):
        cleaned_customer = normalize_identifier(raw_customer)
        cleaned_sort = normalize_identifier(raw_sort)
        return find_orders_unsafe(cleaned_customer, cleaned_sort)

    def lookup_verified_orders(self, raw_customer: str):
        return find_orders_safe(raw_customer.strip())

    def export_invoice_pdf(self, invoice_id: str):
        # Vulnerable: command injection via formatted shell string
        normalized_id = normalize_identifier(invoice_id)
        cmd = f"wkhtmltopdf /var/invoices/{normalized_id}.html /tmp/{normalized_id}.pdf"
        subprocess.run(cmd, shell=True, check=True)
        return f"/tmp/{normalized_id}.pdf"

    def archive_invoice_safe(self, invoice_id: str):
        # False-positive control: strict allowlist + argument array without shell
        safe_id = strict_alphanumeric(invoice_id)
        subprocess.run(["cp", f"/var/invoices/{safe_id}.html", f"/tmp/{safe_id}.html"], shell=False, check=True)
        return f"/tmp/{safe_id}.html"
