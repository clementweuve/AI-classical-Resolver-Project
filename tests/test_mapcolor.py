from classical_ai.problems.map_color import Map_Color
from classical_ai.csp.consistency import AC3
import pytest

@pytest.fixture #equivalent du beforeeach de junit
def model_csp():
    vars = ["AO", "TN", "AM", "Q", "NGS", "V", "T"]
    domains={"AO": ["R", "G", "B"], 
             "TN": ["R", "G", "B"],
             "AM": ["R", "G", "B"],
             "Q": ["R", "G", "B"],
             "NGS": ["R", "G", "B"],
             "V": ["R", "G", "B"],
             "T": ["R", "G", "B"],
             }
    neighbors={"AO": ["TN", "AM"], 
             "TN": ["AO", "AM", "Q"],
             "AM": ["AO", "TN", "Q"],
             "Q": ["TN", "AM", "NGS"],
             "NGS": ["Q", "AM", "V"],
             "V": ["AM", "NGS"],
             "T": [],
    }
    yield vars, domains, neighbors #met en pause le beforeeach et donne les variables au test

    vars.clear()
    domains.clear()
    neighbors.clear()

def test_AC3_basemodel(model_csp):
    vars, domains, neighbors = model_csp
    csp = Map_Color(vars, domains, neighbors)
    assert AC3(csp)==True, "Base Model not validated"

def test_AC3_SmallerDomainOnT(model_csp):
    vars, domains, neighbors = model_csp
    domains["T"] = ["R"]
    csp = Map_Color(vars, domains, neighbors)
    assert AC3(csp)==True, "T with only red should pass"

def test_AC3_ArcWithOnlyOneColor(model_csp):
    vars, domains, neighbors = model_csp
    domains["NGS"] = ["R"]
    domains["Q"] = ["R"]
    csp = Map_Color(vars, domains, neighbors)
    assert AC3(csp)==False, "TN has too many neighbors for only 3 colours"