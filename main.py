import argparse,json,re
RULES={'urgency':r'(?i)\b(urgent|immediately|act now)\b','credential_request':r'(?i)\b(password|verify your account|login details)\b','financial_pressure':r'(?i)\b(payment overdue|wire transfer|gift card)\b','link_present':r'https?://\S+'}
def inspect(message):
 signals=[name for name,regex in RULES.items() if re.search(regex,message)]
 return {'signals':signals,'heuristic_score':len(signals),'note':'Indicators only; not proof of phishing.'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('message');a=p.parse_args();print(json.dumps(inspect(a.message),indent=2))
