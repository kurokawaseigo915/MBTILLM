# 各グループのデータ (割合 %)
data = [
    {"I": 85, "E": 15, "S": 60, "N": 40, "T": 70, "F": 30, "P": 90, "J": 10, "A": 80, "T": 20},
    {"I": 70, "E": 30, "S": 55, "N": 45, "T": 65, "F": 35, "P": 85, "J": 15, "A": 75, "T": 25},
]

# 各グループの重み (例: 各グループの人数や重要度)
weights = [1, 1]

def calculate_weighted_average(data, weights):
    # ラベルごとに重み付き平均を計算
    total_weight = sum(weights)
    aggregated_ratios = {key: 0 for key in data[0].keys()}  # 初期化

    for i, group in enumerate(data):
        for key, value in group.items():
            aggregated_ratios[key] += value * weights[i]

    # 平均値を計算
    for key in aggregated_ratios:
        aggregated_ratios[key] /= total_weight

    return aggregated_ratios

# 結果を計算
aggregated_ratios = calculate_weighted_average(data, weights)

# 性格タイプを判定する関数
def determine_personality(ratios):
    # 各性格の最大値をもとにタイプを判定
    personality = ""
    personality += "I" if ratios["I"] > ratios["E"] else "E"
    personality += "S" if ratios["S"] > ratios["N"] else "N"
    personality += "T" if ratios["T"] > ratios["F"] else "F"
    personality += "P" if ratios["P"] > ratios["J"] else "J"
    personality += "-A" if ratios["A"] > ratios["T"] else "-T"
    return personality

# 性格タイプを計算
personality_type = determine_personality(aggregated_ratios)

# 結果の表示
print("統合された割合:", aggregated_ratios)
print("性格タイプ:", personality_type)
