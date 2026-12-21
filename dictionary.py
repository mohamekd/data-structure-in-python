empInfo = {"id":123,"name":None,"address":{},"dept":"ENG"} #insertion ordered

empInfo["address"]["city"] = "Alexandria"
empInfo["address"]["country"] = "Egypt"

fullName ={"fName":"mohamed","sName":"Abdalla"}
empInfo["name"] = fullName 
empInfo["age"] = 23
empInfo["status"] = "single"
empInfo["hasCar"] = False

for k in empInfo:
        # print(f"{k} : {empInfo[k]}")
    if k == "name":
        print(f"{empInfo["name"]['fName']} {fullName['sName']}")

print(empInfo)