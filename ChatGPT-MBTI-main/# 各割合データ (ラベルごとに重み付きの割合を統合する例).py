# 例: 各ペアのデータ（個数はグループごとに異なる）
data_I_E = [
    {"I": 85, "E": 15}, {"I": 70, "E": 30}, {"I": 85, "E": 15}, {"I": 20, "E": 80},
    {"I": 50, "E": 50}, {"I": 40, "E": 60}, {"I": 50, "E": 50}, {"I": 80, "E": 20},
    {"I": 50, "E": 50}, {"I": 80, "E": 20}, {"I": 90, "E": 10}, {"I": 80, "E": 20}
]

data_S_N = [
    {"S": 75, "N": 25}, {"S": 60, "N": 40}, {"S": 70, "N": 30},{"S": 50, "N": 50}, 
    {"S": 90, "N": 10}, {"S": 30, "N": 70},{"S": 60, "N": 40}, {"S": 70, "N": 30}, 
    {"S": 50, "N": 50}, {"S": 60, "N": 40}
]

data_T_F = [
    {"T": 50, "F": 50}, {"T": 50, "F": 50}, {"T": 25, "F": 75}, {"T": 70, "F": 30}, 
    {"T": 60, "F": 40}, {"T": 15, "F": 75}, {"T": 30, "F": 70}, {"T": 40, "F": 60},
    {"T": 30, "F": 70}, {"T": 70, "F": 30}, {"T": 75, "F": 25}, {"T": 80, "F": 20}, 
    {"T": 50, "F": 50}, {"T": 50, "F": 50}, 
]

data_P_J = [
    {"P": 70, "J": 30}, {"P": 40, "J": 60}, {"P": 75, "J": 25}, {"P": 50, "J": 50},
    {"P": 80, "J": 20}, {"P": 90, "J": 10}, {"P": 30, "J": 70}, {"P": 20, "J": 80},
    {"P": 70, "J": 30}, {"P": 60, "J": 40}, {"P": 70, "J": 30}, {"P": 50, "J": 50},
]

data_A_T1 = [
    {"A": 20, "T1": 80}, {"A": 50, "T1": 50}, {"A": 30, "T1": 70}, {"A": 40, "T1": 60}, 
    {"A": 30, "T1": 70}, {"A": 20, "T1": 80}, {"A": 10, "T1": 90}, {"A": 50, "T1": 50}, 
    {"A": 80, "T1": 20}, {"A": 20, "T1": 80}, {"A": 10, "T1": 90}, {"A": 25, "T1": 75}
]

# 重みリストはデータの個数に応じて動的に生成
def generate_weights(data):
    return [1] * len(data)  # 現在は全て均等重み（1）に設定

weights_I_E = generate_weights(data_I_E)
weights_S_N = generate_weights(data_S_N)
weights_T_F = generate_weights(data_T_F)
weights_P_J = generate_weights(data_P_J)
weights_A_T1 = generate_weights(data_A_T1)

# 重み付き平均を計算する関数
def calculate_weighted_average(data, weights):
    total_weight = sum(weights)
    aggregated_ratios = {key: 0 for key in data[0].keys()}  # 初期化

    for i, group in enumerate(data):
        for key, value in group.items():
            aggregated_ratios[key] += value * weights[i]

    # 平均値を計算
    for key in aggregated_ratios:
        aggregated_ratios[key] /= total_weight

    return aggregated_ratios

# 全ての性格ペアの統合割合を計算
aggregated_I_E = calculate_weighted_average(data_I_E, weights_I_E)
aggregated_S_N = calculate_weighted_average(data_S_N, weights_S_N)
aggregated_T_F = calculate_weighted_average(data_T_F, weights_T_F)
aggregated_P_J = calculate_weighted_average(data_P_J, weights_P_J)
aggregated_A_T1 = calculate_weighted_average(data_A_T1, weights_A_T1)

# 性格タイプを判定する関数
def determine_personality(aggregated_I_E, aggregated_S_N, aggregated_T_F, aggregated_P_J, aggregated_A_T1):
    # 各性格の最大値をもとにタイプを判定
    personality = ""
    personality += "I" if aggregated_I_E["I"] > aggregated_I_E["E"] else "E"
    personality += "S" if aggregated_S_N["S"] > aggregated_S_N["N"] else "N"
    personality += "T" if aggregated_T_F["T"] > aggregated_T_F["F"] else "F"
    personality += "P" if aggregated_P_J["P"] > aggregated_P_J["J"] else "J"
    personality += "-A" if aggregated_A_T1["A"] > aggregated_A_T1["T1"] else "-T"
    return personality

# 性格タイプを計算
personality_type = determine_personality(
    aggregated_I_E, aggregated_S_N, aggregated_T_F, aggregated_P_J, aggregated_A_T1
)

# 結果の表示
print("統合された割合 - IとE:", aggregated_I_E)
print("統合された割合 - SとN:", aggregated_S_N)
print("統合された割合 - TとF:", aggregated_T_F)
print("統合された割合 - PとJ:", aggregated_P_J)
print("統合された割合 - AとT1:", aggregated_A_T1)
print("性格タイプ:", personality_type)
