# common/excel_handler.py
import openpyxl


def read_excel(file_path, sheet_name="Sheet1"):
    """
    读取 Excel 中的测试用例数据，并过滤掉 run 为 'n' 的用例（实现用例筛选）
    """
    wb = openpyxl.load_workbook(file_path)
    sheet = wb[sheet_name]

    # 1. 获取第一行的表头
    headers = [cell.value for cell in sheet[1]]

    data_list = []
    # 2. 从第二行开始遍历数据
    for row in sheet.iter_rows(min_row=2, values_only=True):
        # 将表头和这一行的数据打包成字典，形如：{"case_id": "login_001", "username": "student", ...}
        row_dict = dict(zip(headers, row))

        # 🎯 核心控制：用例筛选！只有当 run 字段为 'y' 时，才加入测试队列
        if row_dict.get('run') == 'y':
            data_list.append(row_dict)

    wb.close()
    return data_list


# 调试代码：可以直接右键运行此文件看看读出的数据对不对
if __name__ == '__main__':
    res = read_excel("../data/login_cases.xlsx")
    print("筛选出的有效用例：", res)