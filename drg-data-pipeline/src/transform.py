
def transform_data(df):
    records = []

    for _, row in df.iterrows():
        record = {
            "year": str(row.get("ANNO", "")),
            "hospital": row.get("AZIENDA", ""),
            "patient": {
                "gender": row.get("SESSO", ""),
                "age": int(row.get("ETA", 0))
            },
            "stay": {
                "days": int(row.get("GIORNATE DEGENZA", 0))
            },
            "diagnosis": {
                "primary": row.get("DIAGNOSI PRINCIPALE", ""),
                "secondary": [
                    row.get("DIAGNOSI CONCOMITANTE 1", ""),
                    row.get("DIAGNOSI CONCOMITANTE 2", "")
                ]
            },
            "drg": {
                "code": row.get("DRG (regionale)", "")
            },
            "reimbursement": {
                "regional": float(row.get("IMPORTO REGIONALE", 0))
            }
        }

        records.append(record)

    return records
