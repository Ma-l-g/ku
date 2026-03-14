def get_number(prompt):
    while True:
        user_input = input(prompt)
        try:
            return float(user_input)
        except ValueError:
            print("输入无效，请输入有效的数字")

def calculator():
    history = []
    print("=" * 40)
    print("欢迎使用四则运算计算器")
    print("=" * 40)
    
    while True:
        print("\n请选择操作：")
        print("1. 加法运算")
        print("2. 减法运算")
        print("3. 乘法运算")
        print("4. 除法运算")
        print("5. 查看历史记录")
        print("6. 退出程序")
        
        choice = input("\n请输入选项（1-6）：")
        
        if choice == '6':
            print("感谢使用计算器，再见！")
            break
        elif choice == '5':
            print("\n" + "=" * 40)
            print("计算历史记录：")
            print("=" * 40)
            if not history:
                print("暂无历史记录")
            else:
                for i, record in enumerate(history, 1):
                    print(f"{i}. {record}")
            continue
        elif choice not in ['1', '2', '3', '4']:
            print("无效选项，请输入1-6")
            continue
        
        num1 = get_number("\n请输入第一个数字：")
        num2 = get_number("请输入第二个数字：")
        
        if choice == '1':
            result = num1 + num2
            operator = '+'
        elif choice == '2':
            result = num1 - num2
            operator = '-'
        elif choice == '3':
            result = num1 * num2
            operator = '*'
        elif choice == '4':
            if num2 == 0:
                print("\n除数不能为零")
                continue
            result = num1 / num2
            operator = '/'
        
        if num1 == int(num1):
            num1_display = int(num1)
        else:
            num1_display = num1
        
        if num2 == int(num2):
            num2_display = int(num2)
        else:
            num2_display = num2
        
        if result == int(result):
            result_display = int(result)
        else:
            result_display = result
        
        expression = f"{num1_display} {operator} {num2_display} = {result_display}"
        print(f"\n计算结果：{expression}")
        history.append(expression)

if __name__ == "__main__":
    calculator()
