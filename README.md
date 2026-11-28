# Conjectures

Open problems and conjectures I've worked on, each with code and a way to verify it yourself.

## Categories

- [Quantum](quantum/) covers quantum information and quantum computing
- [Math](math/) covers number theory, combinatorics, analysis, and more
- [Physics](physics/) covers classical, statistical, and theoretical physics
- [Computer science](computer-science/) covers algorithms, complexity, and AI

## Results

| Category | Problem | Result | Folder |
| --- | --- | --- | --- |
| Quantum | Open Quantum Problem C11 (qubit depolarizing channel quantum capacity threshold) | Certified lower bound raised to q = 0.195675 (p = 2609/40000), up from the published q = 0.194898. The problem itself is still open. | [`quantum/C11-depolarizing-threshold/`](quantum/C11-depolarizing-threshold/) |

## Folder layout

Each problem lives at `<category>/<problem-id>/` with a README (statement, result, method), the code, and the certificate or proof files.
