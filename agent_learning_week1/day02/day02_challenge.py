from day02_data_structure import tasks, Task, get_completed_tasks, get_average_progress, get_unique_owners
# 编写def generate_report(tasks):
# 返回一个字典，至少包含：
# {
#     "total": 5,
#     "completed": 1,
#     "in_progress": 3,
#     "not_started": 1,
#     "average_progress": 66.0,
#     "owners": ["张三", "李四", "王五"]
# }
def get_not_started_tasks(tasks: list[Task]) -> list:
    if not tasks:
        raise ValueError("任务列表不能为空")
    else:
        not_started__tasks = []
        for task in tasks:
            if task['progress'] is None or task['progress'] > 100 or task['progress']< 0:
                raise ValueError("任务进度异常！")
            elif task['progress'] == 0:
                not_started__tasks.append(task)
        return not_started__tasks

def get_in_progress_tasks(tasks: list[Task]) -> list:
    if not tasks:
        raise ValueError("任务列表不能为空")
    else:
        in_progress_tasks = []
        for task in tasks:
            if task['progress'] is None or task['progress'] > 100 or task['progress']< 0:
                raise ValueError("任务进度异常！")
            elif task['progress'] > 0 and task['progress'] < 100:
                in_progress_tasks.append(task)
        return in_progress_tasks


def generate_report(tasks: list[Task]) -> dict:
    if not tasks:
        raise ValueError("任务列表不能为空")
    owners = list(get_unique_owners(tasks))
    return {
        "total": len(tasks),
        "completed": len(get_completed_tasks(tasks)),
        "in_progress": len(get_in_progress_tasks(tasks)),
        "not_started": len(get_not_started_tasks(tasks)),
        "average_progress": get_average_progress(tasks),
        "owners": owners
    }

def main():
    print(generate_report(tasks))
if __name__ == "__main__":
    main()