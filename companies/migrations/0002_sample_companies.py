# Generated manually — sample rows so search works without Excel/MySQL

from django.db import migrations


SAMPLE_ROWS = [
    {
        "docname": "Tata Steel Annual Report",
        "docid": "DOC-TS-001",
        "orgid": "ORG-TATA",
        "ticker": "TATASTEEL",
        "fyedate": "2025-03-31",
        "tablename": "Consolidated",
        "pageno": "12",
        "lastitem": "Yes",
        "currency": "INR",
        "enddate": "2025-03-31",
        "sno": "1",
        "noteno": "1",
        "particulars": "Revenue from operations",
        "amount": "229000.00",
    },
    {
        "docname": "Tata Steel Notes",
        "docid": "DOC-TS-002",
        "orgid": "ORG-TATA",
        "ticker": "TATASTEEL",
        "fyedate": "2025-03-31",
        "tablename": "Notes",
        "pageno": "45",
        "lastitem": "No",
        "currency": "INR",
        "enddate": "2025-03-31",
        "sno": "2",
        "noteno": "2",
        "particulars": "Employee benefit expense",
        "amount": "18500.00",
    },
    {
        "docname": "Infosys Annual Report",
        "docid": "DOC-INFY-001",
        "orgid": "ORG-INFY",
        "ticker": "INFY",
        "fyedate": "2025-03-31",
        "tablename": "Consolidated",
        "pageno": "8",
        "lastitem": "Yes",
        "currency": "INR",
        "enddate": "2025-03-31",
        "sno": "1",
        "noteno": "1",
        "particulars": "Revenue from operations",
        "amount": "153670.00",
    },
    {
        "docname": "NCC Limited Report",
        "docid": "DOC-NCC-001",
        "orgid": "ORG-NCC",
        "ticker": "NCC",
        "fyedate": "2025-03-31",
        "tablename": "Standalone",
        "pageno": "10",
        "lastitem": "Yes",
        "currency": "INR",
        "enddate": "2025-03-31",
        "sno": "1",
        "noteno": "1",
        "particulars": "Contract revenue",
        "amount": "18200.00",
    },
    {
        "docname": "Reliance Industries Report",
        "docid": "DOC-RIL-001",
        "orgid": "ORG-RIL",
        "ticker": "RELIANCE",
        "fyedate": "2025-03-31",
        "tablename": "Consolidated",
        "pageno": "5",
        "lastitem": "Yes",
        "currency": "INR",
        "enddate": "2025-03-31",
        "sno": "1",
        "noteno": "1",
        "particulars": "Revenue from operations",
        "amount": "964690.00",
    },
]


def load_sample(apps, schema_editor):
    # Demo rows exist only for the SQLite deploy; never touch a real MySQL database.
    if schema_editor.connection.vendor != "sqlite":
        return
    Company = apps.get_model("companies", "Company")
    if Company.objects.exists():
        return
    Company.objects.bulk_create([Company(**row) for row in SAMPLE_ROWS])


def unload_sample(apps, schema_editor):
    if schema_editor.connection.vendor != "sqlite":
        return
    Company = apps.get_model("companies", "Company")
    tickers = {row["ticker"] for row in SAMPLE_ROWS}
    Company.objects.filter(ticker__in=tickers).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("companies", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(load_sample, unload_sample),
    ]
