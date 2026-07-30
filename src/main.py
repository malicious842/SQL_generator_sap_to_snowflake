from pathlib import Path
from converter import TYPE_MAPPING,convert_type
import re

# プロジェクトルート
BASE_DIR = Path(__file__).resolve().parent.parent

# 入力フォルダ
input_dir = BASE_DIR / "input"

# 出力フォルダ
output_dir = BASE_DIR / "output"

# 出力フォルダ作成
output_dir.mkdir(parents=True, exist_ok=True)

# SQLファイル取得
sql_files = input_dir.glob("*.sql")

# 変換対象の型だけ検索
type_pattern = "|".join(TYPE_MAPPING.keys())
pattern = rf"\b({type_pattern})\b(\([^)]*\))?"


#ファイル読み込み
for sql_file in sql_files:

    print(f"読み込み: {sql_file.name}")

    # SQL読み込み
    with open(sql_file, "r", encoding="utf-8") as f:
        ddl = f.read()


    # 型だけ変換
    def replace_type(match):
        data_type = match.group(1)
        size = match.group(2) or ""

        converted = convert_type(data_type)
        return f"{converted}{size}"


    converted_ddl = re.sub(
        pattern,
        replace_type,
        ddl
    )


    # 出力ファイル
    output_file = output_dir / sql_file.name


    with open(output_file, "w", encoding="utf-8") as f:
        f.write(converted_ddl)


    print(f"出力: {output_file}")


print("変換完了")