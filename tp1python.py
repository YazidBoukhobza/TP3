from utils import display_graph_from_dict

graph_dict = {
        "A": ["B"],
        "B": [],
        "C": ["A", "B"],
        "D": ["C"],
        "E": ["D", "C"]
    }


display_graph_from_dict(graph_dict)


