from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key=os.getenv("API_KEY")

client = OpenAI(api_key=api_key)

model="gpt-6-luna"

User_Ques=input("\n \t Enter Your Question : >>>>>> ")

response=client.chat.completions.create(
    model=model,
    messages=[
        {"role":"user",
        "content":User_Ques}
    ]
)


input_tokens = response.usage.prompt_tokens
output_tokens = response.usage.completion_tokens
total_tokens = response.usage.total_tokens


ai_response=response.choices[0].message.content


input_cost=(input_tokens*0.1)/1000000 
output_cost=(output_tokens*0.5)/1000000
total_cost = input_cost + output_cost
    

print(f"\n\t=====  Response of AI  =====\n",
        f"\n\tAnsawer of AI : {ai_resp}\n", # type: ignore
        f"\n\t================================================\n",

        f"\n\t=====  token usage ======\n",
        f"\n\tinput_Tokens : {input_tokens}\n",
        f"\n\toutput_Tokens : {output_tokens}\n",
        f"\n\ttotal_Tokens : {total_tokens}\n",

        f"\n\t=====  cost analysis ======\n",
        f"\n\tinput_cost : {input_cost:.8f}$\n",
        f"\n\toutput_cost : {output_cost:.8f}$\n",
        f"\n\ttotal_cost : {total_cost:.8f}$\n",
        f"\n\t================================================\n")
        

