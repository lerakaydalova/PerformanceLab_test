import sys
import json
testing = {}
values_res = {}
def fill_values(testing, values_res):
    if "id" in testing and testing["id"] in values_res:
        testing["value"] = values_res[testing["id"]]
    if "values" in testing:
        for child in testing["values"]:
            fill_values(child, values_res)
values = sys.argv[1]
tests = sys.argv[2]
report = sys.argv[3]
with open(values) as n:
    values_data = json.load(n)
values_res = {i["id"]: i["value"] for i in values_data ["values"]}
with open(tests) as f:
    tests_data = json.load(f)
for test in tests_data["tests"]:
    fill_values(test, values_res)
with open(report, "w") as x:
    json.dump(tests_data, x, indent=2)
    print ("Отчет сохранен в файле report.json")
