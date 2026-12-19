from fbchat import Client
from fbchat.models import Message

# facebook user credentials
username = "19pgp279@iimraipur.ac.in"
password = "ubeT3MD5qUijrev"#Use getpass to hide the password

#Getting a client
client = Client(username, password)

#getting list of users you have texted
users = client.fetchThreadList()

# get the detailed informations about these users
# detailed_users = [list(client.fetchThreadInfo(user.uid).values())[0] for user in users ]

# sort by number of messages
# sorted_detailed_users = sorted(detailed_users, key=lambda u: u.message_count, reverse=True)

# send the msg friend!
#friend=sorted_detailed_users[0]
# for friend in sorted_detailed_users:
# 	print("Friend Name:", friend.name, "with a message count of", friend.message_count)
# 	sent=client.send(Message(msg),thread_id=friend.uid)
# 	if sent:
# 		print("Message sent successfully!") 

def sentMsg(m):
	print('Inside sent Msg')
	for friend in users:
		print("Sending message to :",friend.name)
		sent=client.send(m,thread_id=friend.uid)
		if sent:
			print("Sent successfully")


def getMsg():
	#print('Inside GetMSG')
	f = open("message.txt", "r")
	m_old=f.read()
	f.close()
	m = (client.fetchThreadMessages(thread_id="100000290539877", limit=1))[0]
	print(m, file=open('message.txt','w'))
	f = open("message.txt", "r")
	m_new=f.read()
	f.close()

	if m_old!=m_new:
		print('calling sent Msg')
		sentMsg(m)

getMsg()