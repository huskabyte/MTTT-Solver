import numpy as np
import networkx as nx
import sys
import pickle

class Board:
    def __init__(self, state):
        self.state = state

    def __eq__(self, other):
        for i in range(4):
            a = np.rot90(other.state, i)
            if np.array_equal(a, self.state):
                return True
            if np.array_equal(np.flip(a, 0), self.state):
                return True
        return False

    def print_board(self):
        print(f"{self.state[0][0]}|{self.state[0][1]}|{self.state[0][2]}")
        print(f"-----")
        print(f"{self.state[1][0]}|{self.state[1][1]}|{self.state[1][2]}")
        print(f"-----")
        print(f"{self.state[2][0]}|{self.state[2][1]}|{self.state[2][2]}")

    def check_win(self):
        cmp = np.reshape(np.zeros(9), (3, 3))
        for i in range(3):
            for j in range(3):
                if self.state[i][j] != 0:
                    cmp[i][j] = self.state[i][j]%2+1
        if cmp[0][0] == cmp[0][1] and cmp[0][2] == cmp[0][1] and cmp[0][0] != 0:
            return True
        if cmp[0][0] == cmp[1][1] and cmp[2][2] == cmp[1][1] and cmp[0][0] != 0:
            return True
        if cmp[1][0] == cmp[1][1] and cmp[1][2] == cmp[1][1] and cmp[1][0] != 0:
            return True
        if cmp[2][0] == cmp[2][1] and cmp[2][2] == cmp[2][1] and cmp[2][0] != 0:
            return True
        if cmp[2][0] == cmp[1][1] and cmp[0][2] == cmp[1][1] and cmp[2][0] != 0:
            return True
        if cmp[0][0] == cmp[1][0] and cmp[1][0] == cmp[2][0] and cmp[0][0] != 0:
            return True
        if cmp[0][1] == cmp[1][1] and cmp[1][1] == cmp[2][1] and cmp[0][1] != 0:
            return True
        if cmp[0][2] == cmp[1][2] and cmp[1][2] == cmp[2][2] and cmp[0][2] != 0:
            return True
        return False


def get_valid_moves(moves):
    ret = []
    for i in range(9):
        if i not in moves:
            ret.append(i)
    return ret

def board(moves):
    arr = np.zeros(9, dtype=np.int32)
    for i, j in enumerate(moves):
        arr[j] = int(i+1)
    state = np.reshape(arr, (3, 3))
    return Board(state)

def traverse(G, moves, seen, depth):
    state = board(moves)
    #if depth > 2:
    #  return -1
    try:
        return seen.index(state)
    except ValueError:
        ret = len(seen)
        seen.append(state)
        G.add_node(ret)
        print(f"Depth: {depth}, State ID: {ret}")
        if state.check_win():
            state.print_board()
            return True
        for i in get_valid_moves(moves):
            new = moves[-5:]
            new.append(i)
            rval = traverse(G, new, seen, depth+1)
            if rval >= 0:
                G.add_edge(ret, rval)
        return ret

def get_graph():
    seen = []
    x = "X"
    o = "O"
    xc = "*"
    oc = "@"
    e = " "
    G = nx.DiGraph()
    sys.setrecursionlimit(10**6)
    traverse(G, [], seen, 0)
    with open("graph.pickle", "wb") as f:
        pickle.dump(G, f)
    with open("mappings.pickle", 'wb') as file:
        pickle.dump(seen, file)

if __name__ == "__main__":
    get_graph()
    with open("graph.pickle", "rb") as f:
        G = pickle.load(f)
    nx.write_gexf(G, "graph.gexf")
