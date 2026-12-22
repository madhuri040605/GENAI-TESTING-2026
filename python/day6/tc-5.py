#store 3 test cases asa alist of dicts,print the id's of the ones with priority 1.

test_cases = [
    {"TC_ID": "TC_001", "Priority": 1},
    {"TC_ID": "TC_002", "Priority": 2},
    {"TC_ID": "TC_003", "Priority": 1}
]
for tc in test_cases:
    if tc["Priority"] == 1:
        print(tc["TC_ID"])