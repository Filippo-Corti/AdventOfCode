import sys
from functools import reduce

f = open(sys.argv[1])

beams = {f.readline().find("S"): 1}
layers = [
    {i for i, c in enumerate(line) if c == "^"} for line in f if line.find("^") >= 0
]

count = 0


def pass_through(beams, layer):
    project = lambda beam: ((beam + 1, beam - 1) if beam in layer else (beam,))
        
    def step(state, beam):
        print(beam)
        beams, splitcount = state
        beamidx, count = beam
        projs = project(beamidx)
        for proj in projs:
            beams[proj] = beams.get(proj, 0) + count
        return (beams, splitcount + len(projs) - 1)

    return reduce(step, beams.items(), ({}, 0))


def pass_through_all(beams, layers):
    return reduce(lambda beams, layer: pass_through(beams, layer), layers, beams)


final = pass_through_all(beams, layers)
print(count)
print(sum(final.values()))
