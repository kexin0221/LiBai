# 读取文件
with open('李白诗全集-原始.txt', 'r', encoding='utf-8') as file:
    content = file.read()

# 初始化数据结构
word_pairs = {}
all_chars = set()

# 处理诗歌文本，统计相邻字频次
def process_poems(poem_text):
    lines = poem_text.split('\n')
    for line in lines:
        line = line.strip() # 移除字符串开头和结尾的空白字符
        if not line:
            continue

        # 过滤掉非中文字符
        line = ''.join(char for char in line if '\u4e00' <= char <= '\u9fff')

        # 处理每一行诗句
        for i in range(len(line) - 1):
            current_char = line[i]
            next_char = line[i + 1]

            # 手动检查并初始化字典
            if current_char not in word_pairs:
                word_pairs[current_char] = {}
            if next_char not in word_pairs[current_char]:
                word_pairs[current_char][next_char] = 0

            word_pairs[current_char][next_char] += 1
            all_chars.add(current_char)
            all_chars.add(next_char)

# 获取下一个最可能的字
def get_next_char(current_char):
    if current_char not in word_pairs:
        return None
    next_chars = word_pairs[current_char]
    sorted_chars = sorted(next_chars.items(), key=lambda x: x[1], reverse=True)
    return sorted_chars[0][0]

# 生成一行诗
def generate_poem(start_char, length=5):
    poem_line = [start_char]
    current_char = start_char

    for i in range(length - 1):
        next_char = get_next_char(current_char)
        if not next_char:
            break

        poem_line.append(next_char)
        current_char = next_char

    # 确保生成的诗句长度正确
    if len(poem_line) < length:
        return generate_poem(start_char, length)

    return ''.join(poem_line)

# 处理诗歌文本
process_poems(content)

#输出示例
newPoem = generate_poem('昨')
print(newPoem)