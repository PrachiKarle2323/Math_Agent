from google import genai

client=genai.Client(
    api_key="gemini_api_key"
)

def math_agent(question):
    response=client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            {
               "role":"user",
               "parts":[
                   {
                      "text":(
                          "INSTRUCTION: You are experts in Math only"
                          "If the question is not math-related reply-exactly"
                          "I can't answer this question. Only answer maths-related question"
                          f"QUESTION: {question}"
                      )
                   }
               ] 
            }
        ]
    )
    print(response.text)
    
 
question=input("Hello, How can i help you? ") 

while question:  
   math_agent(question)
   question=input("Would you like me to solve another math problem ?")

# I/p
# Solve: 2x + 5 = 15
# Find x if 3x − 9 = 0
# Find 20% of 450
