# Python 基础知识

> 为了更好地理解 DeepResearch V2 的代码，本文档汇总了需要掌握的 Python 基础知识。

---

## 1. async / await（异步编程）

### 1.1 为什么需要异步？

普通的代码执行是"同步"的，就像排队买票：必须前面的人买完，下一个人才能买。

```python
# 同步写法：3件事必须一件一件做
result1 = get_data_from_internet()  # 等待2秒
result2 = process_data(result1)      # 处理1秒
result3 = save_to_database(result2)   # 保存1秒
# 总耗时：4秒
```

如果用**异步**，程序在等待的时候可以去做其他事：

```python
# 异步写法：等待时可以同时做其他事
result1 = await get_data_from_internet()  # 等待2秒（期间可以去做别的）
result2 = await process_data(result1)      # 处理1秒
result3 = await save_to_database(result2)   # 保存1秒
# 总耗时：仍然是4秒，但如果同时有其他任务可以并行
```

**在 DeepResearch 中的用途**：调用 LLM 需要等待网络响应（1-3秒），异步让程序在这段时间可以处理其他事情。

### 1.2 基础语法

```python
# 定义一个异步函数
async def get_data():
    return "数据"

async def main():
    # 调用异步函数必须用 await
    result = await get_data()
    print(result)

# 执行
import asyncio
asyncio.run(main())
```

### 1.3 async.for 循环

```python
async def fetch_item(item):
    return await call_api(item)

async def main():
    items = [1, 2, 3, 4, 5]

    # 顺序执行（一个个来）
    for item in items:
        result = await fetch_item(item)

    # 并行执行（同时做多个）
    tasks = [fetch_item(item) for item in items]
    results = await asyncio.gather(*tasks)
```

---

## 2. 类（Class）与继承

### 2.1 什么是类？

**类**就像是制作饼干的模具，**实例**（或叫对象）是用模具做出的饼干。

```python
# 定义一个"动物"类
class Animal:
    def __init__(self, name):  # 构造函数，创建实例时自动调用
        self.name = name        # 给实例添加属性

    def speak(self):            # 实例方法
        return "我不知道叫什么"


# 使用
animal = Animal("小动物")     # 创建实例
print(animal.name)             # 访问属性：小动物
print(animal.speak())           # 调用方法：我不知道叫什么
```

### 2.2 继承

子类自动拥有父类的所有属性和方法：

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."


# Dog 继承 Animal（Animal 是 Dog 的父类）
class Dog(Animal):
    def speak(self):              # 重写父类的方法
        return "汪汪汪"


# 使用
dog = Dog("旺财")
print(dog.name)       # 继承自父类：旺财
print(dog.speak())     # 重写后：汪汪汪
```

### 2.3 super() 调用父类方法

```python
class Animal:
    def __init__(self, name):
        self.name = name


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)    # 调用父类的 __init__
        self.breed = breed       # 新增的属性


dog = Dog("旺财", "金毛")
print(dog.name)   # 旺财
print(dog.breed)  # 金毛
```

### 2.4 DeepResearch 中的继承关系

```
BaseAgent（父类）
    ↑
    │
ChiefArchitect / DeepScout / LeadWriter 等（子类）
```

每个 Agent 继承 BaseAgent 后，就自动拥有了：
- `call_llm()` - 调用 LLM
- `parse_json_response()` - 解析 JSON
- `add_message()` - 发送 SSE 消息
- `logger` - 日志记录器

---

## 3. 字典（Dict）

### 3.1 基础操作

```python
# 创建
person = {
    "name": "张三",
    "age": 25,
    "city": "北京"
}

# 访问
print(person["name"])      # 张三
print(person.get("age"))   # 25

# 添加/修改
person["job"] = "工程师"   # 添加新键值对
person["age"] = 26        # 修改已有值

# 删除
del person["city"]

# 遍历
for key, value in person.items():
    print(f"{key}: {value}")
```

### 3.2 嵌套字典

```python
company = {
    "name": "科技公司",
    "employees": {
        "技术部": 50,
        "市场部": 20
    },
    "locations": ["北京", "上海", "深圳"]
}

print(company["employees"]["技术部"])  # 50
print(company["locations"][0])         # 北京
```

### 3.3 get() 方法

```python
data = {"name": "张三"}

print(data.get("name"))      # 张三
print(data.get("age"))       # None（不存在的键返回 None）
print(data.get("age", 0))    # 0（不存在的键返回默认值 0）
```

---

## 4. 类型注解（Type Hint）

### 4.1 为什么要用类型注解？

让代码更清晰，帮助 IDE 和工具检测错误：

```python
# 没有类型注解
def process(data):
    return data["result"] * 2

# 有类型注解
from typing import Dict, Any, List

def process(data: Dict[str, Any]) -> int:
    return int(data["result"]) * 2
```

### 4.2 常用类型

```python
from typing import Dict, List, Tuple, Optional, Any

# 基础类型
name: str = "张三"           # 字符串
age: int = 25               # 整数
price: float = 19.99        # 浮点数
is_active: bool = True       # 布尔值

# 容器类型
numbers: List[int] = [1, 2, 3]                    # 列表
person: Dict[str, str] = {"name": "张三"}          # 字典
coords: Tuple[float, float] = (120.5, 30.2)       # 元组

# Optional：可以是 None
result: Optional[str] = None  # str 或 None

# Any：任意类型
data: Any = "任意类型"        # 什么类型都行
```

### 4.3 TypeDict（类型化字典）

```python
from typing import Dict, Any

# 普通的 Dict[str, Any] 不限制具体字段
user: Dict[str, Any] = {"name": "李四", "age": 30}

# TypedDict 限制必须有特定字段（需额外安装 typing_extensions）
from typing_extensions import TypedDict

class User(TypedDict):
    name: str
    age: int

user: User = {"name": "李四", "age": 30}  # 必须有 name 和 age
```

---

## 5. self 和 super()

### 5.1 self 是什么？

`self` 代表**当前创建的实例**，用于访问实例的属性和方法：

```python
class Counter:
    def __init__(self, initial=0):
        self.count = initial     # 给实例添加 count 属性

    def increment(self):
        self.count += 1         # 访问实例属性

    def get_count(self):
        return self.count        # 返回实例属性


c1 = Counter(10)    # 创建实例 c1
c2 = Counter()       # 创建实例 c2

c1.increment()
print(c1.count)      # 11（c1 独立计数）
print(c2.count)      # 0（c2 独立计数）
```

### 5.2 super() 是什么？

`super()` 用于在子类中调用父类的方法：

```python
class BaseAgent:
    def __init__(self, name, role):
        self.name = name
        self.role = role


class ChiefArchitect(BaseAgent):
    def __init__(self, llm_api_key, llm_base_url, model):
        # 调用父类的 __init__
        super().__init__(
            name="ChiefArchitect",
            role="总架构师"
        )
        # 自己独有的属性
        self.llm_api_key = llm_api_key
        self.llm_base_url = llm_base_url
        self.model = model
```

---

## 6. 字符串格式化

### 6.1 f-string（推荐）

```python
name = "AI"
year = 2024

# 最简洁的方式
print(f"研究课题：{name}")
print(f"{name} 在 {year} 年的市场规模为 5000 亿元")

# 支持表达式
print(f"2 + 3 = {2 + 3}")      # 2 + 3 = 5
print(f"列表长度：{len([1,2,3])}")  # 列表长度：3
```

### 6.2 format() 方法

```python
template = "研究主题：{topic}，共 {count} 个章节"
text = template.format(topic="人工智能", count=5)
# 研究主题：人工智能，共 5 个章节

# 按顺序
template = "{} + {} = {}"
text = template.format(1, 2, 3)  # 1 + 2 = 3

# 按关键字
template = "{name} 的年龄是 {age}"
text = template.format(name="张三", age=25)  # 张三 的年龄是 25
```

### 6.3 百分号格式化（老式）

```python
name = "张三"
score = 95.5
print("学生：%s，成绩：%.1f" % (name, score))
# 学生：张三，成绩：95.5
```

---

## 7. 列表推导式

### 7.1 基础用法

```python
# 传统写法
numbers = [1, 2, 3, 4, 5]
squares = []
for n in numbers:
    squares.append(n * n)
# squares = [1, 4, 9, 16, 25]

# 列表推导式（一行搞定）
squares = [n * n for n in numbers]
# squares = [1, 4, 9, 16, 25]
```

### 7.2 带条件过滤

```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 只保留偶数的平方
even_squares = [n * n for n in numbers if n % 2 == 0]
# even_squares = [4, 16, 36, 64, 100]

# 偶数保留原值，奇数保留平方
transformed = [n if n % 2 == 0 else n * n for n in numbers]
# transformed = [1, 2, 9, 4, 25, 6, 49, 8, 81, 10]
```

### 7.3 多层循环

```python
# 所有两两组合
pairs = [(x, y) for x in [1, 2, 3] for y in [4, 5]]
# pairs = [(1,4), (1,5), (2,4), (2,5), (3,4), (3,5)]
```

---

## 8. for 循环的 else 分支

Python 特有的语法：循环**正常结束**（没有被 break）时执行 else。

```python
# 场景：查找质数
for n in range(2, 10):
    for i in range(2, n):
        if n % i == 0:
            print(f"{n} 不是质数")
            break
    else:  # 只有没被 break 时才执行
        print(f"{n} 是质数")

# 输出：
# 2 是质数
# 3 是质数
# 4 不是质数
# 5 是质数
# ...
```

---

## 9. *args 和 **kwargs

### 9.1 *args（可变位置参数）

```python
# 函数可以接受任意数量的参数
def sum(*numbers):
    total = 0
    for n in numbers:
        total += n
    return total

print(sum(1, 2, 3))        # 6
print(sum(10, 20))          # 30
print(sum())                 # 0

# 调用时也可以展开列表
nums = [1, 2, 3, 4, 5]
print(sum(*nums))           # 15
```

### 9.2 **kwargs（可变关键字参数）

```python
def print_info(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

print_info(name="张三", age=25, city="北京")
# 输出：
# name: 张三
# age: 25
# city: 北京

# 调用时也可以展开字典
data = {"name": "李四", "job": "工程师"}
print_info(**data)
```

### 9.3 组合使用

```python
def func(required, *args, **kwargs):
    print(f"必填参数：{required}")
    print(f"额外位置参数：{args}")
    print(f"额外关键字参数：{kwargs}")

func("必填", 1, 2, 3, name="张三", age=25)
# 必填参数：必填
# 额外位置参数：(1, 2, 3)
# 额外关键字参数：{'name': '张三', 'age': 25}
```

---

## 10. with 语句（上下文管理器）

### 10.1 什么是上下文管理器？

自动处理资源的获取和释放，比如打开文件：

```python
# 传统写法（容易忘记关闭）
file = open("test.txt", "r")
content = file.read()
file.close()  # 容易忘记

# with 写法（自动关闭）
with open("test.txt", "r") as file:
    content = file.read()
# 离开 with 块时自动调用 file.close()
```

### 10.2 自定义上下文管理器

```python
class Timer:
    def __enter__(self):
        import time
        self.start = time.time()
        return self

    def __exit__(self, *args):
        import time
        elapsed = time.time() - self.start
        print(f"耗时：{elapsed:.2f}秒")


with Timer():
    result = sum(range(1000000))
# 输出：耗时：0.05秒
```

---

## 11. lambda 表达式（匿名函数）

### 11.1 基础用法

```python
# 普通函数
def add(a, b):
    return a + b

# lambda（匿名函数）
add = lambda a, b: a + b

print(add(1, 2))  # 3

# 常用于排序
students = [("张三", 85), ("李四", 92), ("王五", 78)]
students_sorted = sorted(students, key=lambda x: x[1], reverse=True)
# 按分数降序排列
```

### 11.2 在 map / filter 中使用

```python
numbers = [1, 2, 3, 4, 5]

# map：对每个元素做操作
squared = list(map(lambda x: x * x, numbers))
# [1, 4, 9, 16, 25]

# filter：过滤元素
evens = list(filter(lambda x: x % 2 == 0, numbers))
# [2, 4]
```

---

## 12. enumerate（带索引的遍历）

```python
fruits = ["苹果", "香蕉", "橙子"]

for i, fruit in enumerate(fruits):
    print(f"{i + 1}. {fruit}")

# 输出：
# 1. 苹果
# 2. 香蕉
# 3. 橙子

# 可以指定起始索引
for i, fruit in enumerate(fruits, start=1):
    print(f"{i}. {fruit}")
```

---

## 13. 切片（Slice）

```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(numbers[2:7])     # [2, 3, 4, 5, 6]（从索引2到7）
print(numbers[:5])      # [0, 1, 2, 3, 4]（从头到5）
print(numbers[5:])       # [5, 6, 7, 8, 9]（从5到尾）
print(numbers[-3:])      # [7, 8, 9]（最后3个）
print(numbers[::2])     # [0, 2, 4, 6, 8]（步长2）
print(numbers[::-1])     # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]（反转）
```

---

## 14. 常见错误处理

### 14.1 try-except

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("不能除以零！")
except Exception as e:
    print(f"发生错误：{e}")
else:
    print("没有错误时执行")
finally:
    print("无论有没有错误都执行")
```

### 14.2 主动抛出异常

```python
def divide(a, b):
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b

try:
    result = divide(10, 0)
except ValueError as e:
    print(e)  # 除数不能为零
```

---

---

## 阅读导航

> **下篇预告**：[2.1_DeepResearch项目全景架构.md](../2_架构总览/2.1_DeepResearch项目全景架构.md) - 了解 DeepResearch V2 项目整体架构

---

> 文档版本：1.0
> 最后更新：2026-03-29
