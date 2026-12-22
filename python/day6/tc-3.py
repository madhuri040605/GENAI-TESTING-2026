
planned = {"TC_001", "TC_002", "TC_003", "TC_004", "TC_005"}
executed = {"TC_001", "TC_003", "TC_005"}
not_executed = planned - executed
print("Planned but not executed test cases:")
print(not_executed)