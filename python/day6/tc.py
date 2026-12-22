tc={"id":"tc-login-02",
    "expected":"incoreect password",
    "priority":1}
print(tc["id"])
tc["status"]="PASS"
print(tc.keys())
print(tc.get("owner","unassigned"))
#user credentails
userid=input("enter the userid")
password=input("enter the pswd")
if userid=="admin" and password=="admin123":
    print("pass")
else:
    print("fail")
