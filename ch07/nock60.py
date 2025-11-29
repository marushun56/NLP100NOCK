train_path = "/home/shunjimaru/myapp/nlp100nock/SST-2/train.tsv"
dev_path = "/home/shunjimaru/myapp/nlp100nock/SST-2/dev.tsv"

def count_labels(path, name):
    pos_score = 0
    neg_score = 0
    with open(path, "r") as f:
        next(f)  # ヘッダーをスキップ
        for line in f:#一行ごとにテキストを読み込む
            cols = line.strip().split('\t')
            if len(cols) < 2:
                continue
            label = cols[-1]
            if label == "0":
                neg_score += 1
            elif label == "1":
                pos_score += 1
    print(f"{name}: positive is {pos_score} | negative is {neg_score}")

count_labels(train_path, "Train")
count_labels(dev_path, "Dev")