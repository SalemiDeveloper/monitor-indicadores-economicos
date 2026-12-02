def transform_selic(records: list[dict]) -> list[dict]:
    transformed_records = []

    for record in records:
        transformed_record = {
            "indicador": "SELIC",
            "data": record["data"],
            "valor": record["valor"],
            "periodicidade": "diaria"
        }

        transformed_records.append(transformed_record)

    # Organizar os registros cronologicamente
    transformed_records.sort(key=lambda item: item["data"])

    return transformed_records