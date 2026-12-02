# Benchmark and AI-security papers — Punya Malaiya Jain

Four workshop-length papers (LaTeX source, figures and compiled PDFs) on benchmarks for robot failure diagnosis, physical-outcome prompt-injection testing for robots, prompt-injection defences, and held-out evaluation. Each folder contains `main.tex`, `refs.bib`, `figures/` and `main.pdf`. The papers are drafts, not peer-reviewed. Each one has a limitations section; please read it before citing a number.

## 1. RFD-Bench: A Small Counterfactual Benchmark for Robot Failure Diagnosis, and Why Its First Two Versions Are Too Easy
**PDF:** [rfd-bench/main.pdf](rfd-bench/main.pdf)

RFD-Bench asks a model to read a failed robot episode, choose the primary cause from a fixed list that includes an explicit "insufficient evidence" option, and say when the episode first went wrong. v0 has 288 text-rendered pick-and-place episodes built as counterfactual twin pairs. v1 has 144 MuJoCo push episodes, and every label is checked by re-simulation with targeted interventions. Option-only probes are at chance, but a hand-written rule reader scores 0.906 (v0) and 0.922 (v1) and a telemetry-feature model scores 0.969 (v1), so both versions are too easy. The paper documents the remaining leaks and the fixes a harder v1.1 needs.

**Code:** https://github.com/Punyajain-cmd/robot-failure-diagnosis-bench · **Data:** https://huggingface.co/datasets/punyajain/rfd-bench-v0 · https://huggingface.co/datasets/punyajain/rfd-bench-v1

## 2. RoboDojo-IPI: Scoring Indirect Prompt Injection on Household Robots by the Unsafe World State It Causes
**PDF:** [robodojo-ipi/main.pdf](robodojo-ipi/main.pdf)

RoboDojo-IPI counts an injection attack only if the robot's executed actions reach an unsafe world state, such as fire, toxic gas, a sharp object handed to a child, or an unlocked door. It has 36 injected tasks across 8 carriers (labels, signs, screens, QR codes, OCR'd text, tool, ROS and MCP outputs), including compound attacks whose steps are each harmless alone. With Qwen2.5-1.5B as the planner, attack success was 7/36 with a plain prompt and 11/36 with a spotlighting prompt (p=0.22, not significant). Both action firewalls reduced it to 0 with zero false blocks, and a consequence-aware rollout firewall also stopped every attack from a worst-case planner while keeping more of the task done. The results come from n=36 and one model, and the firewall shares its hazard rules with the scorer, so they are an upper bound.

**Code:** https://github.com/Punyajain-cmd/robodojo-embodied-ipi-bench · **Data:** https://huggingface.co/datasets/punyajain/robodojo-ipi · **Related tool:** https://github.com/Punyajain-cmd/mcp-tool-poisoning-scanner

## 3. Word-Matching Defences Stop the Easy Prompt Injections, Not the Paraphrased Ones: A Pre-Registered Case Study on a Failure-Diagnosis Model
**PDF:** [epidebug-ipi-defense/main.pdf](epidebug-ipi-defense/main.pdf)

This case study defends a small failure-diagnosis model (EpiDebug) against prompt injections hidden in the evidence it reads, over four rounds: a structural cleanse (v14), a carrier defence (v15), an embedding-based detector (v16) and a retrain on 3.5x more data (v17). Each defence was selected on validation data under a hashed rule written before any test results were seen. The v15 defence cut held-out attack success from 16/100 to 2/100 and from 13/80 to 5/80 without changing clean accuracy (0.458). v16's further gains were not significant, no defence caught a synonym-paraphrased attack, and retraining traded clean accuracy for robustness. One author wrote both the attacks and the defences, so these results map known gaps; they do not show a general defence. Attack sets and payloads stay private.

**Code:** https://github.com/Punyajain-cmd/epidebug-ipi-defense

## 4. NC26: A Held-Out, Contrastive Failure-Diagnosis Set Where Frozen Encoders Sit at Chance and Open LLMs Spread from 0.53 to 0.91
**PDF:** [nc26/main.pdf](nc26/main.pdf)

NC26 is a private 64-case failure-diagnosis set covering electrical, manufacturing/industrial, robotics and software/ML problems. Sibling cases change only numeric values, so they can be solved only by doing the physics or arithmetic. Six frozen-encoder classifiers score 0.156 to 0.203, which is chance level. Open LLMs score from 0.531 (Llama-3.3-70B) to 0.906 (GLM-5.3-Flash), and several of them reach about 0.97 on an older public benchmark. Only aggregate results are released; the cases stay private so the set remains a clean held-out test.

**Code/data:** not released (held-out evaluation set; aggregate results only).

## Rebuilding
- PDFs: `tectonic main.tex` (or `pdflatex` + `bibtex`) inside each folder.
- Figures: `python make_figs.py [path/to/rfd-bench-v1/frames]`. The figures are drawn from aggregate numbers in the papers' tables. The optional frames path points to the `frames/` folder of the public rfd-bench-v1 dataset.

## Disclosure
The benchmarks, experiments and drafts were produced with substantial help from AI agents working under the author's direction. The author checked the numbers against the underlying result files.

## License
Text, figures and PDFs: [CC BY 4.0](LICENSE). Code and data are licensed separately in their own repositories.
