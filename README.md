### Example
Input:
```py
decode_from_string("00020101021126680016ID.CO.TELKOM.WWW011893600898027659489802150001952765948980303UMI51440014ID.CO.QRIS.WWW0215ID20232753344640303UMI5204839853033605502015802ID5919Yayasan Peduli Anak6015KAB. LOMBOK BAR61058337162220511420234255680703A016304DD7F")
```

Output:
```py
{'payload_format_indicator': '01',
 'point_of_initiation_method': 'STATIC',
 'merchant_information_26': {'global_unique_identifier': 'ID.CO.TELKOM.WWW',
  'merchant_pan': '936008980276594898',
  'merchant_id': '000195276594898',
  'merchant_criteria': 'UMI'},
 'merchant_information_51': {'global_unique_identifier': 'ID.CO.QRIS.WWW',
  'merchant_id': 'ID2023275334464',
  'merchant_criteria': 'UMI'},
 'mcc': '8398',
 'transaction_currency': 'RUPIAH',
 'tip_indicator': 'INPUT_TIP',
 'country_code': 'ID',
 'merchant_name': 'Yayasan Peduli Anak',
 'merchant_city': 'KAB. LOMBOK BAR',
 'merchant_postal_code': '83371',
 'additional_data': {'reference_label': '42023425568',
  'terminal_label': 'A01'},
 'crc': 'DD7F'}
```
