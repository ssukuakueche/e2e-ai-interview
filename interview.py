from config import PROMPT_SYSTEM_CANDIDATE, PROMPT_SYSTEM_INTERVIEW
def start_interview(ind, cand):
    print('\nStarting interview.....\n')
    subject = input('Informe qual é a vaga de emprego: ')
    messageInd = [{"role": "system", "content": PROMPT_SYSTEM_INTERVIEW + subject}]
    messageCand = [{"role": "system", "content": PROMPT_SYSTEM_CANDIDATE + subject}]
    while True:
        response = str(ind.chat.completions.create(
        model="deepseek-v4-pro",
            messages=messageInd,
            stream=False,
            #reasoning_effort="high",
            #extra_body={"thinking": {"type": "enabled"}}
        ).choices[0].message.content)
        print(f'Interviewer: {response}\n')
        if response.find('É TUDO') != -1:
            break
        messageInd.append({'role': 'system', 'content' : response})
        messageCand.append({'role': 'user', 'content': response})
        response = str(cand.chat.completions.create(
            model="deepseek-v4-pro",
            messages=messageCand,
            stream=False,
            #reasoning_effort="high",
            #extra_body={"thinking": {"type": "enabled"}}
        ).choices[0].message.content)
        messageInd.append({'role': 'user', 'content': response})
        messageCand.append({'role': 'system', 'content': response})
        print(f'Candidate: {response}\n')
        
        
