1:概要
SAP HANAのDDLファイルを読み込み、Snowflakeで利用できるDDLへ変換するツールです。現在は型変換を中心に実装しており、入力フォルダ内の複数DDLを一括変換できます。


2:機能
inputフォルダ内の複数DDLを一括処理
SAP HANA型からSnowflake型への変換
変換後DDLをoutputフォルダへ出力
元のDDL構造（テーブル名・カラム名・制約など）を維持


3:対応している型
SAP HANA:Snowflake
NVARCHAR:VARCHAR
VARCHAR:VARCHAR
DECIMAL:NUMBER
INTEGER:INTEGER
BIGINT:BIGINT
DATE:DATE
TIMESTAMP:TIMESTAMP_NTZ