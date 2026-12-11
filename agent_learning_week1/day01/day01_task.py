#练习 1：编写任务状态判断函数
def get_task_status(progress: int):
    if progress < 0 or progress > 100:
        raise ValueError("进度必须在 0 到 100 之间")
    elif progress == 100 :
        return "已完成"
    elif progress >= 80:
        return "正常推进"
    elif progress >= 40:
        return "需要关注"
    else:
        return "存在风险"
#练习 2：编写战略任务创建函数
def create_task(name, owner, priority="普通", progress=0):
    if progress < 0 or progress > 100:
        raise ValueError("进度必须在 0 到 100 之间")
    return {
        "name": name,
        "owner": owner,
        "priority": priority,
        "progress": progress
    }
#print("======================练习 3：编写任务汇总函数==========================")
def calculate_average_progress(*progress_list):
    # if not progress: 问题 2：空参数判断不够准确。 判断的是总和是否为 0，而不是有没有传入参数。
    # if progress is None: progress_list为空时progress值为0，所以判断不会触发。
    if not progress_list:
        raise ValueError("参数不能为空")
    for i in progress_list:
        if i  < 0 or i > 100:
            raise ValueError("进度必须在 0 到 100 之间")
    # return progress  问题 1：返回的是总和，不是平均值。
    return  sum(progress_list)/len(progress_list)
def main():
    try:
        print("======================练习 1：编写任务状态判断函数==========================")
        print(get_task_status(100))
        print(get_task_status(85))
        print(get_task_status(50))
        print(get_task_status(20))
        print(get_task_status(120))
    except ValueError as e:
        print(f"输入错误：{e}")
    try:
        print("======================练习 2：编写战略任务创建函数==========================")
        print(create_task("权限治理项目", "张三", "高", 30))
        print(create_task("AI共创项目", "李四"))
    except ValueError as e:
        print(f"输入错误：{e}")

    try:
        print("======================练习 3：编写任务汇总函数==========================")
        print(calculate_average_progress(60, 70, 80))
        print(calculate_average_progress(60, 110, 80))
        print(calculate_average_progress(60, -11, 80))
        print(calculate_average_progress())
        return
    except ValueError as e:
        print(f"输入错误：{e}")

if __name__ == '__main__':
    main()