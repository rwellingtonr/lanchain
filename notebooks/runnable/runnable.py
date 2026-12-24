from langchain_core.runnables import (
  RunnableLambda,
  RunnableParallel,
  RunnablePassthrough,
)


def add_one(a: int)-> int:
  return a + 1

def add_two(a : int)-> int:
  return a + 2

def add_three(a : int)-> int:
  return a + 3

def multiply_pi(input: int)-> float:
  return input * 3.1415

# Simples
runnable_add_two = RunnableLambda(add_two)

runnable_add_two_result = runnable_add_two.invoke(2)
print(f"Runnable simples: {runnable_add_two_result}")

# Sequência
runnable_multiply_pi = RunnableLambda(multiply_pi)

sequence = runnable_add_two | runnable_multiply_pi

response_pipe = sequence.invoke(2)
print(f"Runnable sequencial: {response_pipe}")

# Paralelo
#

sequence_parallel = runnable_add_two | RunnableParallel({
  "add_one": RunnableLambda(add_one),
  "add_three": RunnableLambda(add_three)
})

print(f"Runnable paralelo: {sequence_parallel.invoke(4)}")


# Passthrough
chain = RunnablePassthrough() | RunnablePassthrough() | RunnablePassthrough()

print(f"Passthrough: {chain.invoke('Passando sem alteração')}")


# Passthrough + Transformação

def to_uppercase(input: str)-> str:
  return input.upper()

chain = RunnablePassthrough() | RunnableLambda(to_uppercase) | RunnablePassthrough()

print(f"Passthrough com Transformação: {chain.invoke('oi...')}")


""" Exemplo 6 - Operador Assign """

runnable = RunnablePassthrough() | RunnablePassthrough.assign(multiplica_3=lambda x: x["num"] * 3)

print(f"Assign: {runnable.invoke({"num": 3})}")
