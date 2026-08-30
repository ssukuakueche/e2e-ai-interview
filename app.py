from dotenv import load_dotenv
from client import getClient
from interview import start_interview

load_dotenv()
candidate  = getClient()
interview  = getClient()

while True:
  op = int(input('E2E AI INTERVIEW\n1. Começar uma entrevista\n2. Sair: '))
  if op == 2:
      break
  start_interview(interview, candidate)