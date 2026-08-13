from decimal import Decimal, InvalidOperation

import pandas as pd
from django.core.management.base import BaseCommand

from companies.models import Company


COLUMN_MAP = {
    "DocName": ("docname", 150),
    "DocID": ("docid", 100),
    "OrgID": ("orgid", 100),
    "Ticker": ("ticker", 200),
    "FYEDate": ("fyedate", 50),
    "TableName": ("tablename", 150),
    "PageNo": ("pageno", 50),
    "LastItem": ("lastitem", 50),
    "Currency": ("currency", 20),
    "EndDate": ("enddate", 50),
    "Sno": ("sno", 50),
    "NoteNo": ("noteno", 50),
    "Particulars": ("particulars", None),
}


def clean_text(value, max_length):
    if value is None or pd.isna(value):
        return ""
    if isinstance(value, pd.Timestamp):
        text = value.strftime("%Y-%m-%d")
    elif isinstance(value, float) and value.is_integer():
        text = str(int(value))
    else:
        text = str(value).strip()
    return text[:max_length] if max_length else text


def clean_amount(value):
    try:
        if pd.isna(value):
            return Decimal("0.00")
        return Decimal(str(value)).quantize(Decimal("0.01"))
    except (InvalidOperation, ValueError, TypeError):
        return Decimal("0.00")


class Command(BaseCommand):
    help = "Import company financial rows from an Excel workbook into the database"

    def add_arguments(self, parser):
        parser.add_argument(
            "excel_file",
            nargs="?",
            default="companies/company.xlsx",
            help="Path to the .xlsx file to import",
        )
        parser.add_argument(
            "--replace",
            action="store_true",
            help="Delete existing rows for each ticker in the file before importing",
        )

    def handle(self, *args, **options):
        excel_file = options["excel_file"]

        try:
            df = pd.read_excel(excel_file, engine="openpyxl").dropna(how="all")
        except FileNotFoundError:
            self.stderr.write(self.style.ERROR(f"File not found: {excel_file}"))
            return
        except Exception as exc:
            self.stderr.write(self.style.ERROR(f"Could not read {excel_file}: {exc}"))
            return

        missing = [column for column in COLUMN_MAP if column not in df.columns]
        if missing:
            self.stderr.write(
                self.style.ERROR(f"Missing expected columns: {', '.join(missing)}")
            )
            return

        if options["replace"]:
            tickers = {clean_text(t, 200) for t in df["Ticker"]}
            deleted, _ = Company.objects.filter(ticker__in=tickers).delete()
            self.stdout.write(f"Removed {deleted} existing rows for {len(tickers)} ticker(s)")

        records = []
        for _, row in df.iterrows():
            fields = {
                field: clean_text(row.get(column), limit)
                for column, (field, limit) in COLUMN_MAP.items()
            }
            fields["amount"] = clean_amount(row.get("Amount"))
            records.append(Company(**fields))

        Company.objects.bulk_create(records, batch_size=500)

        self.stdout.write(
            self.style.SUCCESS(f"Import completed! Rows added: {len(records)}")
        )
