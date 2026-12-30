##ACTIVITY1
  ##      create a class
  ##      1.chatbot(c):response(),report()
    ##      2.rag(c):response(),report()
     ##     3.agent(c):response(),report()
     ##   4.basetest(p)
   ## Attribute  
   ## 1.test id 
   ## 2.test Name 
   ## 3.test execution
   ## 4.test status  
class BaseTest:
    def __init__(self,test_id,test_name,test_execution,test_status):
        self.test_id=test_id
        self.test_name=test_name
        self.test_execution=test_execution
        self.test_status=test_status
    def report(self):
        print("TEST ID:",self.test_id)
        print("TEST ID:",self.test_name)
        print("TEST ID:",self.test_execution)
        print("TEST ID:",self.test_status)
class chatbot(BaseTest):
    def response(self):
        print("chatbot is working")
class rag(BaseTest):
    def response(self):
        print("RAG is working")
class agent(BaseTest):
    def response(self):
        print("Agent is working")
chat=chatbot(101,"chatbot testing","completed","PASS")
chat.response()
chat.report()
RAG=rag(102,"rag test","completed","PASS")
RAG.response()
RAG.report()
AGENT=agent(103,"agent test","completed","PASS")
AGENT.response()
AGENT.report()