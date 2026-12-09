# **Day 1 **

## 习题

#### **练习 1：编写任务状态判断函数**

请你独立完成下面的要求：

定义函数：

```
get_task_status(progress)
```

要求：

- 进度等于 100，返回 `"已完成"`。
- 进度大于等于 80，返回 `"正常推进"`。
- 进度大于等于 40，返回 `"需要关注"`。
- 其他情况，返回 `"存在风险"`。
- 进度小于 0 或大于 100，抛出 `ValueError` 异常。

测试：

```
print(get_task_status(100))print(get_task_status(85))print(get_task_status(50))print(get_task_status(20))print(get_task_status(120))
```

你应该能够预测前四次输出，并理解第五次为什么报错。

#### **练习 2：编写战略任务创建函数**

定义：

```
create_task(name, owner, priority="普通", progress=0)
```

要求：

返回一个字典，例如：

```
{    "name": "权限治理项目",    "owner": "张三",    "priority": "高",    "progress": 30}
```

要求：

- name 和 owner 必须传入。
- priority 默认是普通。
- progress 默认是 0。
- progress 只能在 0～100 之间。
- 返回字典，不要只使用 print。

调用示例：

```
task1 = create_task("权限治理项目", "张三")task2 = create_task(    "Agent平台建设",    "李四",    priority="高",    progress=30)print(task1)print(task2)
```

#### **练习 3：编写任务汇总函数**

定义：

```
calculate_average_progress(*progress_list)
```

要求：

- 可以传入任意数量的任务进度。
- 返回所有任务的平均进度。
- 如果没有传入任何数据，抛出 `ValueError`。
- 如果有进度不在 0～100 之间，也抛出 `ValueError`。

调用示例：

```
print(calculate_average_progress(80, 60, 100))
```

预期结果：

```
80.0
```

### **独立挑战（约 15 分钟）**

本环节暂时禁止 AI 生成代码

现在假设公司要开发一个战略任务统计功能。

已经有如下数据：

```
tasks = [    {"name": "权限治理", "owner": "张三", "progress": 90},    {"name": "Agent建设", "owner": "李四", "progress": 40},    {"name": "数据治理", "owner": "王五", "progress": 100},    {"name": "业务优化", "owner": "赵六", "progress": 20}]
```

你需要设计两个函数：

**函数一：get****_****task****_****status(progress)**

沿用前面练习的状态判断规则。

**函数二：generate****_****report(tasks)**

要求：

1. 接收一个任务列表。
2. 统计任务总数。
3. 统计已完成任务数。
4. 计算平均完成进度。
5. 统计存在风险的任务。
6. 返回一个字典，不能只打印结果。

最终结果结构参考：

```
{    "total": 4,    "completed": 1,    "average_progress": 62.5,    "risk_tasks": ["业务优化"]}
```

注意：这是一个小型业务需求拆解练习。

你需要自己思考：

- 哪些逻辑适合封装成独立函数？
- `generate_report()` 是否应该重复编写状态判断逻辑？
- 应该使用 `return` 还是 `print`？
- 如果任务进度数据不合法怎么办？

## **课后复盘**

- 今天最容易犯的错误是什么？

  1. 不了解不同数据类型对应的`bool()` 结果，**空容器和零通常是假，非空容器和非零数值通常是真*；
  2. 在定义函数时没有先做输入校验，再执行业务逻辑；
  3. 抛出 ValueError异常时异常信息提示不完整；

- 为什么要先做输入校验，再执行业务逻辑？

  输入校验有三个作用：

  - 保证数据合法性。
  - 避免错误数据污染后续计算。
  - 让异常尽早暴露，方便定位问题。

- 如果让你重新写一次 `generate_report()`，你会如何拆分函数？

  1. 我会把get_task_status的值存储起来避免重复调用
  2. 如果传入空列表，`sum_progress / tasks_num` 会发生除零错误。需要考虑空列表的情况