# Employee 员工类，保存员工的信息和方法

class Employee:
    # 定义构造方法
    def __init__(self, name, employee_id, position,salary):   # 初始化员工信息
        self.name = name
        self.employee_id = employee_id
        self.position = position
        self.salary = salary
    # 定义方法
    def promote(self,new_position):
        self.position = new_position
        print(f"{self.name}的职位已经晋升为{self.position}")
        self.salary *= 1.2
        print(f"{self.name}的工资提升了20%，现在工资为{self.salary}元")
    def meeting(self,meeting_topics):
        print(f"{self.name}参加了{meeting_topics}的会议")
    def leave(self):
        print(f"{self.name}请假了")
    def __str__(self):
        return f"{self.name}的ID为{self.employee_id},职位为{self.position},工资为{self.salary}元"

employee = Employee(name="张三",employee_id="002",position="员工",salary=5000)
employee.promote("经理")
employee.meeting("项目上线")

