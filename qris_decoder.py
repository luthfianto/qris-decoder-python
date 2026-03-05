TAGS_ARRAY = [
    {"id": "00", "name": "payload_format_indicator"},
    {"id": "01", "name": "point_of_initiation_method"},
    {"id": "02", "name": "merchant_principal_visa"},
    {"id": "04", "name": "merchant_principal_mastercard"},
    {
        "id": "26",
        "name": "merchant_information_26",
        "children": [
            {"id": "00", "name": "global_unique_identifier"},
            {"id": "01", "name": "merchant_pan"},
            {"id": "02", "name": "merchant_id"},
            {"id": "03", "name": "merchant_criteria"},
        ],
    },
    {
        "id": "27",
        "name": "merchant_information_27",
        "children": [
            {"id": "00", "name": "global_unique_identifier"},
            {"id": "01", "name": "merchant_pan"},
            {"id": "02", "name": "merchant_id"},
            {"id": "03", "name": "merchant_criteria"},
        ],
    },
    {
        "id": "50",
        "name": "merchant_information_50",
        "children": [
            {"id": "00", "name": "global_unique_identifier"},
            {"id": "01", "name": "merchant_pan"},
            {"id": "02", "name": "merchant_id"},
            {"id": "03", "name": "merchant_criteria"},
        ],
    },
    {
        "id": "51",
        "name": "merchant_information_51",
        "children": [
            {"id": "00", "name": "global_unique_identifier"},
            {"id": "01", "name": "merchant_pan"},
            {"id": "02", "name": "merchant_id"},
            {"id": "03", "name": "merchant_criteria"},
        ],
    },
    {"id": "52", "name": "mcc"},
    {"id": "53", "name": "transaction_currency"},
    {"id": "54", "name": "transaction_amount"},
    {"id": "55", "name": "tip_indicator"},
    {"id": "56", "name": "fixed_tip_amount"},
    {"id": "57", "name": "percentage_tip_amount"},
    {"id": "58", "name": "country_code"},
    {"id": "59", "name": "merchant_name"},
    {"id": "60", "name": "merchant_city"},
    {"id": "61", "name": "merchant_postal_code"},
    {
        "id": "62",
        "name": "additional_data",
        "children": [
            {"id": "00", "name": "billing_ide"},
            {"id": "01", "name": "bill_number"},
            {"id": "02", "name": "mobile_number"},
            {"id": "03", "name": "store_label"},
            {"id": "04", "name": "loyalty_number"},
            {"id": "05", "name": "reference_label"},
            {"id": "06", "name": "customer_label"},
            {"id": "07", "name": "terminal_label"},
            {"id": "08", "name": "purpose_of_transaction"},
            {"id": "09", "name": "additional_consumer_data"},
            {"id": "10", "name": "merchant_tax_id"},
            {"id": "11", "name": "merchant_channel"},
        ],
    },
    {"id": "63", "name": "crc"},
]


def _decode_tag_value(tag_name: str, value):
    if tag_name == "point_of_initiation_method":
        if value == "11":
            return "STATIC"
        if value == "12":
            return "DYNAMIC"
        return value

    if tag_name == "transaction_currency":
        return "RUPIAH" if value == "360" else value

    if tag_name == "tip_indicator":
        return {
            "01": "INPUT_TIP",
            "02": "FIXED_TIP",
            "03": "FIXED_TIP_PERCENTAGE",
        }.get(value, value)

    if tag_name in ["fixed_tip_amount", "transaction_amount", "percentage_tip_amount"]:
        try:
            return float(value)
        except:
            return value

    return value


def _parse(tags, qr_payload: str):
    data = {}
    index = 0

    while index < len(qr_payload):
        tag_id = qr_payload[index : index + 2]
        length = int(qr_payload[index + 2 : index + 4])
        value = qr_payload[index + 4 : index + 4 + length]

        tag_def = next((t for t in tags if t["id"] == tag_id), None)

        if tag_def:
            if "children" in tag_def:
                data[tag_def["name"]] = _parse(tag_def["children"], value)
            else:
                decoded_value = _decode_tag_value(tag_def["name"], value)
                data[tag_def["name"]] = decoded_value

        index += length + 4

    return data


def decode_from_string(qris_payload: str):
    return _parse(TAGS_ARRAY, qris_payload)
