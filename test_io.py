"""测试 Python 的 IO 语句"""

# 1. 标准输入输出
name = input("请输入你的名字: ")
print(f"你好, {name}!")

# 2. 写入文件
with open("demo.txt", "w", encoding="utf-8") as f:
    f.write("第一行内容\n")
    f.write("第二行内容\n")
    f.writelines(["第三行\n", "第四行\n"])

# 3. 读取文件
with open("demo.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print("整个文件内容:")
    print(content)

# 4. 按行读取
with open("demo.txt", "r", encoding="utf-8") as f:
    for i, line in enumerate(f, 1):
        print(f"第 {i} 行: {line.strip()}")

# 5. 追加模式
with open("demo.txt", "a", encoding="utf-8") as f:
    f.write("追加的一行\n")

print("IO 测试完成")
