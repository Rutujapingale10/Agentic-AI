from openai import OpenAI
#from dotenv import load_dotenv

class Agent:
    def __init__(self,
                 name:str = "Agent",
                 role:str = "Personal Assistant",
                 instruction:str = "Help user with any question",
                 model:str = "gpt-4o-mini",
                 temprature:float= 0.7,
    ):
        self.name = name
        self.role = role
        self.instruction = instruction
        self.model = model
        self.temprature = temprature

        #initiate the OpenAI client
        #load_dotenv
        self.client = OpenAI(api_key= "voc-1845285558153663500560269e0c828346ff0.26210322")
        #client = OpenAI()


    def invoke(self,message:str)->str:
        """send user message to llm and return response"""

        #create system prompt
        system_prompt = f"""
You are {self.name}, acting as a {self.role},instruction:{self.instruction}"""
        print(f"System Prompt:\n{system_prompt}\n")
        
        #call LLM
        response = self.client.chat.completions.create(
            model= self.model,
            temperature= self.temprature,
            messages = [
                {"role" : "system", "content": system_prompt.strip()},
                {"role" : "user", "content": message}
            ]
        )
        #Return the response text
        return response.choices[0].message.content.strip()
    

    #running the agent in a loop to interact with user
if __name__ == "__main__":
        agent = Agent(name = "smartbot",
                      role = "a helpful assistant",
                      instruction = "answer clearly and concisely",
                      model = "gpt-4o-mini",
                      temprature = 0.7
                      )
        print("Welcome to the Agent! Type 'exit' to quit.")
        while True:
            user_input = input("You: ")
            if user_input.lower() == "exit":
                print("Goodbye!")
                break
            response = agent.invoke(user_input)
            print(f"{agent.name}: {response}")
