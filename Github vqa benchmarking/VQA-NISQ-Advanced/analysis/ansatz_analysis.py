
def analyze_ansatz_depth(depths, energies):
    results = []
    for d,e in zip(depths, energies):
        results.append({"depth":d,"energy":e})
    return results
