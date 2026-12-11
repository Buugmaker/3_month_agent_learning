from typing import TypedDict
# 练习 1：数据结构基础
# 完成以下任务：
# 1. 创建一个包含 5 个任务名称的列表。
# 2. 添加一个新任务。
# 3. 删除其中一个任务。
# 4. 创建一个包含 3 个状态的元组。
# 5. 创建一个包含 3 个负责人的集合，其中故意放入一个重复姓名，观察结果。
# 6. 创建一个任务字典，包含 id、name、owner、progress 四个字段，并修改进度。
task_list = ["交通违法查询","车辆年检查询","保养计划查询","营运投诉查询","营运违法查询"]
task_list.append("账单查询")
task_list.remove("营运违法查询")
progress_tuple = ("待开始","进行中","已完成")
owner_set = {"张三","李四","李四"}
task_dict = {"id": "task0001","name": "交通违法查询","owner": "张三","progress": "待开始"}
task_dict['progress'] = 90

# 练习 3：类型注解
# 使用 TypedDict 定义 Task 类型，并给练习 2 中至少两个函数添加参数和返回值类型注解。
class Task(TypedDict):
    id: int
    name: str
    owner: str
    progress: int

# 练习 2：嵌套数据处理
# 使用下面的数据：
tasks = [
    {"id": 1001, "name": "权限治理", "owner": "张三", "progress": 90},
    {"id": 1002, "name": "Agent建设", "owner": "李四", "progress": 40},
    {"id": 1003, "name": "数据治理", "owner": "王五", "progress": 100},
    {"id": 1004, "name": "业务优化", "owner": "张三", "progress": 20},
    {"id": 1005, "name": "智能客服", "owner": "李四", "progress": 80}
]

# 编写函数完成：
# - get_all_task_names(tasks)：返回所有任务名称。
def get_all_task_names(tasks: list[Task]) -> list[str]:
    if not tasks:
        raise ValueError("任务列表不能为空")
    name_list = []
    for task in tasks:
        name_list.append(task['name'])
    return name_list

# - get_tasks_by_owner(tasks, owner)：返回指定负责人的所有任务。
def get_tasks_by_owner(tasks: list[Task], owner: str) -> list[Task]:
    if not tasks:
        raise ValueError("任务列表不能为空")
    elif owner is None:
        raise ValueError("负责人不能为空")
    else:
        owner_matched_tasks = []
        for task in tasks:
            if task['owner'] == owner:
                owner_matched_tasks.append(task)
        return owner_matched_tasks

# - get_completed_tasks(tasks)：返回进度为 100 的任务。
def get_completed_tasks(tasks: list[Task]) -> list[Task]:
    if not tasks:
        raise ValueError("任务列表不能为空")
    else:
        progress_matched_tasks = []
        for task in tasks:
            # if task['progress'] > 100 or task['progress'] < 0 or task['progress'] is None: 如果task['progress']是None，Python会优先执行None>100,这时就会直接抛出 TypeError，而不是定义好的 ValueError，这涉及今天需要额外掌握的知识点：短路求值。Python 中的 or 会从左向右判断
            if task['progress'] is None or task['progress'] < 0 or task['progress'] > 100:
                raise ValueError("任务进度异常！")
            elif task['progress'] == 100:
                progress_matched_tasks.append(task)
        return progress_matched_tasks


# - get_unique_owners(tasks)：返回不重复的负责人集合。
def get_unique_owners(tasks: list[Task]) -> set[str]:
    if not tasks:
        raise ValueError("任务列表不能为空")

    # Python中创建空容器的方式如下：
    # 空列表[]或list(),
    # 空元组()或tuple()
    # 空字典{}或dict()
    # 空集合set()
    # tasks_owner_set = {"占位"}
    tasks_owner_set = set()
    for task in tasks:
        # if task['owner'] is None or task['owner'] == '': 在负责人预期为空字符串或 None 的情况下，可以简化为：if not task['owner']:
        if not task['owner']:
            raise ValueError("任务负责人不能为空！")
        else:
            tasks_owner_set.add(task['owner'])
    # tasks_owner_set.remove("占位")
    return tasks_owner_set


# - get_average_progress(tasks)：返回所有任务的平均进度。
def get_average_progress(tasks: list[Task]) -> float:
    if not tasks:
        raise ValueError("任务列表不能为空")
    else:
        progress_sum = 0
        for task in tasks:
            if task['progress'] is None or task['progress'] < 0 or task['progress'] > 100:
                raise ValueError("任务进度异常！")
            else:
                progress_sum += task['progress']
        return round(progress_sum/len(tasks), 1)

# 要求：使用函数和 return，不要只用 print 输出。
def main():
    print(get_all_task_names(tasks))
    print(get_tasks_by_owner(tasks,"李四"))
    print(get_completed_tasks(tasks))
    print(get_unique_owners(tasks))
    print(get_average_progress(tasks))

if __name__ == "__main__":
    main()