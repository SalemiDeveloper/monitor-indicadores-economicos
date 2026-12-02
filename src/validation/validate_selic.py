
from datetime import datetime, date
from decimal import Decimal, InvalidOperation


def validate_selic(records: list[dict]) -> tuple[list[dict], list[dict]]:
    valid_records = []
    rejected_records = []

    processed_dates = set()

    for index, record in enumerate(records, start=1):
        errors = []

        raw_date = record.get("data")
        raw_value = record.get("valor")

        # Validar campos obrigatórios
        if not raw_date:
            errors.append("Data não informada.")

        if raw_value is None or raw_value == "":
            errors.append("Valor não informado.")

        parsed_date = None
        parsed_value = None

        # Validar data
        if raw_date:
            try:
                parsed_date = datetime.strptime(
                    raw_date, "%d/%m/%Y"
                ).date()

                if parsed_date > date.today():
                    errors.append("Data futura.")

                if parsed_date in processed_dates:
                    errors.append("Data duplicada.")

            except ValueError:
                errors.append("Formato de data inválido.")

        # Validar valor
        if raw_value is not None and raw_value != "":
            try:
                parsed_value = Decimal(str(raw_value))

                if not parsed_value.is_finite():
                    errors.append("Valor não é finito.")
                elif parsed_value <= 0:
                    errors.append("Valor deve ser positivo.")

            except InvalidOperation:
                errors.append("Valor não numérico.")

        if errors:
            rejected_records.append({
                "registro": index,
                "dados": record,
                "motivos": errors
            })
            continue

        processed_dates.add(parsed_date)

        valid_records.append({
            "data": parsed_date.isoformat(),
            "valor": str(parsed_value)
        })

    return valid_records, rejected_records
