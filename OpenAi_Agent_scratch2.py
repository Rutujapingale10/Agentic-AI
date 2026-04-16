		
		
		
	class Agent:
  def __init__(self, name, role, instructions, model="gpt-3.5-turbo", temperature=0.7):
    self.name = name
    self.role = role
    self.instructions = instructions
    self.model = model
    self.temperature = temperature

  def invoke(self, message: str) -> str:
    messages = [
        {"role": "system", "content": f"{self.role}. {self.instructions}"},
        {"role": "user", "content": message}
    ]
    response = client.chat.completions.create(
        model=self.model,
        temperature=self.temperature,
        messages=messages
    )
    return response.choices[0].message.content
	
	
	default_agent = Agent(name="default", role="You are a personal assistant", instructions="Answer as helpfully as possible.")
print(default_agent.invoke("What is the capital of France?"))

travel_agent = Agent(name="travel", role="You are a travel assistant", instructions="Offer travel recommendations.", temperature=0.9)
print(travel_agent.invoke("Where should I go for vacation in December?"))

math_tutor_agent = Agent(name="math", role="You are a math tutor", instructions="Explain math concepts clearly.")
print(math_tutor_agent.invoke("How do I solve a quadratic equation?"))

storyteller_agent = Agent(name="story", role="You are a creative storyteller", instructions="Invent engaging and imaginative stories.", temperature=1.0)
print(storyteller_agent.invoke("Tell me a story about a dragon and a wizard."))


	
	
