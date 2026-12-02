
def transform_indicator(
    records: list[dict],
    indicator: str,
    periodicity: str
) -> list[dict]:

    transformed_records = []

    for record in records:
        transformed_record = {
            "indicador": indicator,
            "data": record["data"],
            "valor": record["valor"],
            "periodicidade": periodicity
        }

        transformed_records.append(transformed_record)

    transformed_records.sort(key=lambda item: item["data"])

    return transformed_records
