class Tester:
    def __init__(self,tester_id, tester_name):
        self.tester_id=tester_id
        self.tester_name=tester_name
    def login(self):
        print("tester logged in")
class ManualTester(Tester):
    def execute_manual_test(self):
        print("manual tester is working")
class AutomationTester(Tester):
    def execute_automation_tester(self):
        print("automation tester is working")
maunal=ManualTester(11100,"madhuri")
maunal.login()
maunal.execute_manual_test()
automation=AutomationTester(11100,"archana")
automation.login()
automation.execute_automation_tester()


