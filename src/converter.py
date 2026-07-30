#SAP_HANAの変数型をsnowflakeの型に変更します
#"SAP_HANA":"Snowflake"
TYPE_MAPPING = {
    "NVARCHAR": "VARCHAR",
    "VARCHAR": "VARCHAR",
    "DECIMAL": "NUMBER",
    "INTEGER": "INTEGER",
    "BIGINT": "BIGINT",
    "DATE": "DATE",
    "TIMESTAMP": "TIMESTAMP_NTZ"
}


def convert_type(sap_type):
    return TYPE_MAPPING.get(sap_type.upper(), sap_type)