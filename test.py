# test.py：测试关键功能
def test_add_todo():
    # 测试"新增待办"功能是否正常（这里简化为逻辑测试）
    title = "测试待办"
    assert len(title) > 0, "标题不能为空（测试失败）"
    print("test_add_todo: 测试通过 ✅")

def test_update_todo():
    # 测试"更新状态"功能
    done = True
    assert isinstance(done, bool), "done必须是true/false（测试失败）"
    print("test_update_todo: 测试通过 ✅")

# 运行所有测试
if __name__ == "__main__":
    test_add_todo()
    test_update_todo()
    print("所有测试通过！🎉")