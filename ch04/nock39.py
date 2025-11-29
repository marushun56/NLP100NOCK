import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# フォントファイルのパスを直接指定
jp_font_path = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
jp_font = fm.FontProperties(fname=jp_font_path)


exclude = {"|", "=", ">", "<"}
words = []
freqs = []
with open("nock36_results/full_result.txt", encoding="utf-8") as f:
    for line in f:
        if ":" in line:
            word, freq = line.strip().split(":", 1)
            word = word.strip()
            freq = freq.strip()
            # | = < > または数字のみの単語、freqが数字でないものを除外
            if word in exclude or word.isdigit() or not freq.isdigit():
                continue
            words.append(word)
            freqs.append(int(freq))

ranks = list(range(1, len(freqs[:60]) + 1))

plt.figure(figsize=(10, 7))
plt.scatter(ranks, freqs[:60])
plt.xscale('log')
plt.yscale('log')
plt.xlabel("順位", fontproperties=jp_font)
plt.ylabel("出現頻度", fontproperties=jp_font)
plt.title("上位60語のZipf則（両対数プロット）", fontproperties=jp_font)
plt.xticks(fontproperties=jp_font)
plt.yticks(fontproperties=jp_font)
plt.tight_layout()
plt.show()