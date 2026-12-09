import day01_task
# 要求：
# 1. 接收一个任务列表。
# 2. 统计任务总数。
# 3. 统计已完成任务数。
# 4. 计算平均完成进度。
# 5. 统计存在风险的任务。
# 6. 返回一个字典，不能只打印结果。

# 有两个改进点：
# 1. 对同一个任务调用了两次 get_task_status()，可以先把结果存入变量，再判断是否已完成或存在风险。
# 2. 如果传入空列表，sum_progress / tasks_num 会发生除零错误。需要考虑空列表的情况。
# 这两个不是当前最严重的问题，但属于良好的工程习惯。

tasks = [
    {"name": "权限治理", "owner": "张三", "progress": 90},
    {"name": "Agent建设", "owner": "李四", "progress": 40},
    {"name": "数据治理", "owner": "王五", "progress": 100},
    {"name": "业务优化", "owner": "赵六", "progress": 20}
]
def generate_report(tasks):
    tasks_num = len(tasks)
    completed = 0
    sum_progress = 0
    risk_tasks = []
    for task in tasks:
        if day01_task.get_task_status(task['progress']) == '已完成':
            completed += 1
        sum_progress += task['progress']
        if day01_task.get_task_status(task['progress']) == '存在风险':
            risk_tasks.append(task['name'])
    return {
    "total": tasks_num,
    "completed": completed,
    "average_progress": sum_progress/tasks_num,
    "risk_tasks": risk_tasks
}

print(generate_report(tasks))
