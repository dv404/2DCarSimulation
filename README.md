# 2D Car Simulation

A 2D self-driving car simulation built with Pygame and NEAT (NeuroEvolution of Augmenting Topologies). Instead of using multiple linear regression, the simulation evolves feed-forward neural networks that learn to drive on a procedurally generated road.

## How it works

- Each car has eight road-distance sensors and a normalized speed input.
- Its neural network produces four outputs: accelerate, brake, turn left, and turn right.
- Cars earn fitness from forward progress. Cars that collide, fall too far behind, reverse, or stop are removed from the current generation.
- NEAT evolves a population of 50 genomes using the settings in `config_file.txt`. The simulation displays the leading car's network, score, and generation.

## Setup and run

Use Python 3.12 and run the commands from the repository root. The following dependency versions were checked together on Python 3.12.

```bash
git clone https://github.com/dv404/2DCarSimulation.git
cd 2DCarSimulation
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install pygame==2.6.1 neat-python==0.92 numpy==2.5.5 scipy==1.18.1
python main.py
```

On Windows, activate the environment with `.venv\Scripts\activate` instead. A graphical desktop is required for the simulation window. The bundled sprites and NEAT configuration are located relative to the source files, so you can also launch `main.py` by its path from another directory. Close the window to stop the simulation.

## Source layout

| File | Purpose |
| --- | --- |
| `main.py` | NEAT training loop and simulation entry point |
| `car.py` | Car movement, sensors, and collision detection |
| `road.py` | Procedural road generation and geometry |
| `world.py` | Display and camera position |
| `NNdraw.py`, `node.py` | Neural network visualization |
| `config_file.txt`, `config_variables.py` | NEAT and simulation settings |

## Verification

A headless smoke test on Python 3.12.16 verified sprite loading, road and car initialization, nine sensor/speed inputs, four neural network outputs, and car movement. The entry point reached generation 0 without an exception during a bounded launch. This is not a full graphical or training-convergence benchmark.

Run the headless sprite-path regression check with `python -m unittest discover -s tests -v` from the repository root. It verifies every car sprite and the brake sprite from both the repository root and an unrelated working directory.
