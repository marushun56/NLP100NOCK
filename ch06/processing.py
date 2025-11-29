# ファイルパス
input_file = "/home/shunjimaru/myapp/nlp100nock/ch06/country_names.txt"
output_file = "/home/shunjimaru/myapp/nlp100nock/ch06/country_names_modified.txt"

# ファイルを読み込み、空白をアンダースコアに置き換え
with open(input_file, "r", encoding="utf-8") as infile, open(output_file, "w", encoding="utf-8") as outfile:
    for i, line in enumerate(infile):
        # ヘッダー行はそのまま書き込む
        if i == 0:
            outfile.write(line)
            continue
        
        # 国名部分（2列目）をアンダースコアに置き換え
        parts = line.split(",")
        if len(parts) > 1:  # 分割後に2列目が存在するか確認
            parts[1] = parts[1].replace(" ", "_")
        
        outfile.write(",".join(parts))

print(f"Modified file saved to: {output_file}")