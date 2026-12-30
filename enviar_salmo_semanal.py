import os, json, urllib.request, datetime
salmos=[("Salmo 23:1","O Senhor é o meu pastor; nada me faltará.","https://youtu.be/CbZGUHiCoxo"),("Salmo 30:5","O choro pode durar uma noite, mas a alegria vem pela manhã.","https://youtu.be/ho8D0ZYOKgU"),("Salmo 121:1-2","Elevo os olhos para os montes: de onde me virá o socorro? O meu socorro vem do Senhor.","https://youtu.be/szKgkJW8_S8"),("Salmo 66:1-2","Cantai a glória do seu nome.","https://youtu.be/3TrwhOJFSp8"),("Salmo 10:1","Por que te escondes, Senhor?","https://youtu.be/noa-6sPqFqg"),("Salmo 18:2","O Senhor é a minha rocha.","https://youtu.be/dU0pj_4J6r4"),("Salmo 7:1","Senhor, meu Deus, em ti me refugio.","https://youtu.be/R67VgBNd61k")]
s=salmos[datetime.date.today().isocalendar()[1]%len(salmos)]
data={"sender":{"name":"Salmos em Cores","email":os.environ["BREVO_SENDER_EMAIL"]},"to":[{"email":os.environ["BREVO_SENDER_EMAIL"]}],"subject":f"Um encontro semanal 🙏 {s[0]}","htmlContent":f"<h2>{s[0]}</h2><p>{s[1]}</p><p><a href='{s[2]}'>Ouvir o louvor</a></p><p>Salmos em Cores 🙏</p>","listIds":[int(os.environ["BREVO_LIST_ID"])]}
# Brevo campaign via transactional to list is not direct; create campaign
camp={"name":"Salmo semanal","subject":data["subject"],"sender":data["sender"],"type":"classic","htmlContent":data["htmlContent"],"recipients":{"listIds":data["listIds"]}}
req=urllib.request.Request("https://api.brevo.com/v3/emailCampaigns",data=json.dumps(camp).encode(),headers={"api-key":os.environ["BREVO_API_KEY"],"Content-Type":"application/json"},method="POST")
with urllib.request.urlopen(req) as r: cid=json.load(r)["id"]
req=urllib.request.Request(f"https://api.brevo.com/v3/emailCampaigns/{cid}/sendNow",data=b"{}",headers={"api-key":os.environ["BREVO_API_KEY"],"Content-Type":"application/json"},method="POST")
urllib.request.urlopen(req); print("enviado",cid)
