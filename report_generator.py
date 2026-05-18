
def calculateAverage(Backend,frontend,design):
    total=Backend+frontend+design
    return total/3
def getGrade(Backend,frontend,design):
    average=calculateAverage(Backend,frontend,design)
    if(average>=80):
        return("A")
    elif(average>=70):
        return("B")
    elif(average>=60):
        return("C")
    elif(average>=50):   
        return("D")
    elif(average<50):
        return("E")
    else:
        return("none")
def calculateReport(name,Backend,frontend,design):
    avg=calculateAverage(Backend,frontend,design)
    grade=getGrade(Backend,frontend,design)
    report={
        "name":name,
        "Backend":Backend,
        "frontend":frontend,
        "design":design,
        "average":round(avg,2),
        "grade":grade
         } 
    return report
name=(input("Enter student name:"))
Backend=int(input("enter student backend marks:"))
frontend=int(input("Enter student backend marks:"))
design=int(input("Enter student design marks :"))
finalReport=  calculateReport(name,Backend,frontend,design)
print(finalReport)
