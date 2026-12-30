from  dataclasses import dataclass
@dataclass
class Testcase:
    test_id:int
    test_title:str
    expected:str
    actual:str
    status:str
test_cases=[
    Testcase(101,"verify login","success","success","passes"),
    Testcase(102,"verify login button","sucess","not working","failed")
]
for test in test_cases:
    print(test)