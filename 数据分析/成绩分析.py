import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

matplotlib.rcParams['font.family'] = 'Arial Unicode MS'  # Mac 中文字体

# 模拟数据
data = {
    '姓名': ['张三', '李四', '王五', '赵六', '陈七', '刘八', '孙九', '周十'],
    '语文': [85, 92, 78, 65, 90, 88, 72, 95],
    '数学': [90, 88, 95, 70, 85, 60, 80, 92],
    '英语': [78, 85, 80, 88, 72, 91, 68, 87],
}

df = pd.DataFrame(data)

# 计算每个人的总分和平均分
df['总分'] = df['语文'] + df['数学'] + df['英语']
df['平均分'] = (df['总分'] / 3).round(1)

print('===== 成绩表 =====')
print(df.to_string(index=False))

print('\n===== 各科统计 =====')
for subject in ['语文', '数学', '英语']:
    print(f'{subject} — 平均:{df[subject].mean():.1f}  最高:{df[subject].max()}  最低:{df[subject].min()}')

print('\n===== 总分排名 =====')
ranking = df[['姓名', '总分', '平均分']].sort_values('总分', ascending=False).reset_index(drop=True)
ranking.index += 1
print(ranking.to_string())

# 画图
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle('学生成绩分析', fontsize=16)

# 柱状图：每人总分
axes[0].bar(df['姓名'], df['总分'], color='steelblue')
axes[0].set_title('各学生总分')
axes[0].set_ylabel('总分')
axes[0].set_ylim(0, 300)
for i, v in enumerate(df['总分']):
    axes[0].text(i, v + 3, str(v), ha='center', fontsize=9)

# 折线图：三科对比
for subject, color in zip(['语文', '数学', '英语'], ['tomato', 'steelblue', 'seagreen']):
    axes[1].plot(df['姓名'], df[subject], marker='o', label=subject, color=color)
axes[1].set_title('各科成绩对比')
axes[1].set_ylabel('分数')
axes[1].legend()

plt.tight_layout()
plt.show()
