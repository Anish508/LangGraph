from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Literal

class QuadState(TypedDict):
      a:int
      b:int
      c:int

      equation:str
      discriminant: float
      result: str

def show_eqn(state: QuadState):
      equation = f"{state['a']}x2{state['b']}x{state['c']}"
      return {'equation': equation}

def calculate_disc(state: QuadState):
      disc = state['b']**2 - (4 * state['a'] * state['c'])

      return {"discriminant": disc }

def real_rt(state: QuadState):

      root1 = (-state["b"] + state['discriminant'] ** 0.5) / (2 * state['a'])
      root2 = (-state["b"] - state['discriminant'] ** 0.5) / (2 * state['a'])

      result = f'The roots are {root1} and {root2}'

      return {'result': result }
def rep_root(state: QuadState):

    root = (-state["b"]) / (2 * state["a"])
    result = f'The only repeateing root is {root}'
    return {'result': result }
    
def no_real_rt(state: QuadState):
      result = 'no real roots'
      return {'result': result }
graph = StateGraph(QuadState)

def check_condition(state:QuadState)->Literal['real_rt', 'rep_root', 'no_real_rt']:
      if state['discriminant'] > 0:
            return 'real_rt'
      elif state['discriminant'] == 0:
            return 'rep_root'
      else:
            return 'no_real_rt'
      

graph.add_node('show_eqn', show_eqn)
graph.add_node('calculate_disc', calculate_disc)
graph.add_node('real_rt', real_rt)
graph.add_node('rep_root', rep_root)
graph.add_node('no_real_rt', no_real_rt)

graph.add_edge(START, 'show_eqn')
graph.add_edge('show_eqn', 'calculate_disc')

graph.add_conditional_edges('calculate_disc', check_condition)
graph.add_edge('real_rt' , END)
graph.add_edge('rep_root', END)
graph.add_edge('no_real_rt', END)

wf = graph.compile()

initial_state = {
      'a': 2,
      'b':4,
      'c':2
}

result = wf.invoke(initial_state)

print(result)