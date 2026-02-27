import streamlit as st
import pandas as pd
import calendar


st.title("Finance Assistant")

question = st.text_input("Ask any question you want!")

month = "January"

rev = "revenue"

bud = "budget"

mar = "margin"

run = "runway"

ope = "opex"

pro = "proxy"

month = ""

year = ""

file = "data.xlsx"

def revenue(month, year):
    af =  pd.read_excel('data.xlsx', "actuals")
    
    bf = pd.read_excel('data.xlsx', "budget")
    if month == "" and year == "":
        af[af["account_category"] == "Revenue"].head()
        bf[bf["account_category"] == "Revenue"].head()
        revAct = af[af["amount"].sum]
        budAct = bf[bf["amount"].sum]
        return revAct - budAct
    else:
        mon = findMonth(month)
        date = year + "-" + findMonth(month)
        af[af["account_category"] == "Revenue"].head()
        af[af["month"] == date].head()
        bf[bf["account_category"] == "Revenue"].head()
        bf[bf["month"] == date].head()
        revAct = af["amount"].sum()
        budAct = bf["amount"].sum()
        return budAct - revAct

def margin(month, year):
    rev = revenue(month, year)
    a =  pd.read_excel('data.xlsx')
    af = a["actuals"]
    
    if month == "" and year == "":
        af[af["account_category"] == "COGS"].head()
    else:
        date = year + "-" + findMonth(month)
        af[af["account_category"] == "COGS"].head()
        af[af["month"] == date].head()
    
    sumCOG = af["amount"].sum
    answer = (rev-sumCOG)/ rev
    return answer

def opex(month, year):
    a =  pd.read_excel('data.xlsx')
    af = a["actuals"]
    
    if year == "":
        year = "2025"
    mon = findMonth(month)
    date = year + "-" + mon
    af[af["month"] == date].head()
    af[af["account_category"] == "Opex:Marketing"].head()
    opm = af["amount"]
    af[af["account_category"] == "Opex:Sales"].head()
    ops = af["amount"]
    af[af["account_category"] == "Opex:R&D"].head()
    oprd = af["amount"]
    af[af["account_category"] == "Opex:Admin"].head()
    opa = af["amount"]

    answer = [opm, ops, oprd, opa]
    return answer
    
def proxy(month, year):
    rev = revenue(month, year)
    cog = margin * rev
    op = opex(month,year)
    opf = op.sum
    answer = rev - cog - opf
    return answer

def runway():
    a =  pd.read_excel('data.xlsx')
    af = a["actuals"]
    
    date1 = "2025-12"
    date2 = "2025-11"
    date3 = "2025-10"
    af[af["month"] == date1 or af["month"] == date2 or af["month"] == date3].head()
    af[af["account_category"] == "Revenue"].head()
    totalRev = af["amount"].sum
    af[af["account_category"] == "Opex:Marketing" or af["account_category"] == "Opex:R&D" or af["account_category"] == "Opex:Sales" or af["account_category"] == "Opex:Admin" or af["account_category"] == "COGS"].head()
    expenses = af["amount"].sum
    
    netB = expenses -totalRev
    answer = netB / 3
    return answer

def findMonth(month):
    if(month.upper() == "JANUARY"):
        return "01"
    if(month.upper() == "FEBUARY"):
        return "02"
    if(month.upper() == "MARCH"):
        return "03"
    if(month.upper() == "APRIL"):
        return "04"
    if(month.upper() == "MAY"):
        return "05"
    if(month.upper() == "JUNE"):
        return "06"
    if(month.upper() == "JULY"):
        return "07"
    if(month.upper() == "AUGUST"):
        return "08"
    if(month.upper() == "SEPTEMBER"):
        return "09"
    if(month.upper() == "OCTOBER"):
        return "10"
    if(month.upper() == "NOVEBER"):
        return "11"
    if(month.upper() == "DECEMBER"):
        return "12"
    return ""
   

for item in month:
    if item in question.upper:
        month = item

if "2025" in question:
    year = "2025"

if "2024" in question:
    year = "2025"

if "2023" in question:
    year = "2025"

if(rev.upper() in question.upper()):
    answer = revenue(month, year)
    st.write("Your revenue vs. budget for that period was: $" + str(answer))

if(mar.upper() in question.upper()):
    answer = margin(month, year)
    st.write("Your margin for that period was: $" + answer)

if(ope.upper() in question.upper()):
    answer = opex(month, year)
    st.write("Your Opex for that period was: $" + answer)

if(pro.upper() in question.upper()):
    proxy(month, year)

if(run.upper() in question.upper()):
    runway()


