<h1 align="center">Dr. J. Siva Ramakrishna</h1>

<p align="center">
  Associate Professor • Machine learning researcher<br/>
  Conformal prediction • Medical imaging • Uncertainty quantification<br/>
  G. Pulla Reddy Engineering College, Kurnool, India
</p>

<p align="center">
  <a href="https://scholar.google.com/citations?user=P7l0TlkAAAAJ&hl=en"><img alt="Google Scholar" src="https://img.shields.io/badge/Google_Scholar-black?logo=googlescholar"/></a>
  <a href="https://orcid.org/0000-0003-0673-055X"><img alt="ORCID" src="https://img.shields.io/badge/ORCID-black?logo=orcid"/></a>
  <a href="https://www.linkedin.com/in/siva-ramakrishna-70594b18"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-black"/></a>
</p>

---

# 👋 About Me

I study when machine learning models can be trusted, especially on medical data collected at different hospitals. My Ph.D. (M. S. Ramaiah University of Applied Sciences, 2023) covered machine learning for functional MRI, and I have more than 13 years of engineering teaching experience. I also hold an AICTE QIP-PG certificate in AI and machine learning from IIIT Nagpur (2025).

### Current Focus
- Conformal prediction that holds up at hospitals the model has never seen
- Autism classification from resting-state fMRI (ABIDE I)
- Finding mislabelled training data with tabular foundation models
- Calibrated error bounds for 3D reconstruction

---

# 🔬 Research Projects

### [CARA](https://github.com/sivahari1/CARA)
Rotation averaging for structure-from-motion that returns calibrated error bounds for each camera along with the rotations. The repository regenerates every table and figure in the paper, submitted to *Image and Vision Computing* (2026).

### [SiteGuard-CP](https://github.com/sivahari1/SiteGuard-CP)
Tests whether a "90% coverage" guarantee survives at a new hospital. Across 18 held-out ABIDE I sites, the two label-free repairs cut the number of sites below 85% coverage from 3 to 0, with slightly larger prediction sets. The paper is accepted at the International Conference on Computing and Artificial Intelligence for E-health Systems, NIT Goa (2026).

### [Coverage Shortfall Decomposition](https://github.com/sivahari1/coverage-shortfall-decomposition)
Shows, for each site, how much lost coverage reweighting could repair and how much needs labelled data from that site. Installable Python package with tests and a one-minute demo.

```bash
git clone https://github.com/sivahari1/coverage-shortfall-decomposition.git
cd coverage-shortfall-decomposition && pip install -e .
python scripts/run_abide.py --seeds 2 --features tangent --atlas sim
```

### [In-Context Data Valuation](https://github.com/sivahari1/in-context-data-valuation)
Uses TabPFN v2 to find mislabelled training examples, compared with KNN-Shapley, Data-OOB, TMC-Shapley and Cleanlab. Includes all 108 saved benchmark runs.

### [Research Project Health](https://github.com/sivahari1/research-project-health)
Predicts which research trajectories are likely to stall, using public OpenAlex data and SHAP explanations. The pilot covers 265 authors and 9,132 snapshots. [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.22304734-black)](https://doi.org/10.5281/zenodo.22304734)

---

# 🛠 Applications

| Project | What it does | Built with |
|---|---|---|
| [Fieldbox](https://github.com/sivahari1/fieldbox) ([live demo](https://sivahari1.github.io/fieldbox/)) | Browser tool for drawing bounding boxes and exporting to COCO, YOLO or Pascal VOC | JavaScript, IndexedDB |
| [jstudyroom](https://github.com/sivahari1/FlibBook-Production) | Document sharing platform with access control, watermarking and payments | Next.js, TypeScript, Prisma, Supabase |
| [Smart Home Power Simulator](https://github.com/sivahari1/power-simulator-v2) | Simulates household devices and live power use for teaching | React, Node.js, Socket.IO |

---

# 🚀 Tech Stack

**Languages**

![Python](https://img.shields.io/badge/Python-black?logo=python)
![Java](https://img.shields.io/badge/Java-black?logo=openjdk)
![TypeScript](https://img.shields.io/badge/TypeScript-black?logo=typescript)
![JavaScript](https://img.shields.io/badge/JavaScript-black?logo=javascript)
![LaTeX](https://img.shields.io/badge/LaTeX-black?logo=latex)

**Machine learning**

![PyTorch](https://img.shields.io/badge/PyTorch-black?logo=pytorch)
![TensorFlow](https://img.shields.io/badge/TensorFlow-black?logo=tensorflow)
![Keras](https://img.shields.io/badge/Keras-black?logo=keras)
![scikit-learn](https://img.shields.io/badge/scikit--learn-black?logo=scikitlearn)
![XGBoost](https://img.shields.io/badge/XGBoost-black)
![pandas](https://img.shields.io/badge/pandas-black?logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-black?logo=numpy)
![SciPy](https://img.shields.io/badge/SciPy-black?logo=scipy)

**Brain imaging, signals and quantum**

![nilearn](https://img.shields.io/badge/nilearn-black)
![MNE-Python](https://img.shields.io/badge/MNE--Python-black)
![FSL](https://img.shields.io/badge/FSL-black)
![Qiskit](https://img.shields.io/badge/Qiskit-black?logo=qiskit)

**Web**

![React](https://img.shields.io/badge/React-black?logo=react)
![Next.js](https://img.shields.io/badge/Next.js-black?logo=nextdotjs)
![Node.js](https://img.shields.io/badge/Node.js-black?logo=nodedotjs)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-black?logo=tailwindcss)

---

# 📊 GitHub Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img alt="Repository counts and main languages" src="assets/stats-light.svg">
</picture>

### Recently updated

<!-- recent:start -->
- [in-context-data-valuation](https://github.com/sivahari1/in-context-data-valuation) (28 Dec 2026)
- [coverage-shortfall-decomposition](https://github.com/sivahari1/coverage-shortfall-decomposition) (03 Dec 2026)
- [CARA](https://github.com/sivahari1/CARA) (24 Nov 2026)
- [SiteGuard-CP](https://github.com/sivahari1/SiteGuard-CP) (29 Oct 2026)
- [FlibBook-Production](https://github.com/sivahari1/FlibBook-Production) (15 Sep 2026)
<!-- recent:end -->

---

# 📚 Selected Publications

**Accepted in 2026**

- *SiteGuard-CP: Auditing and Repairing Conformal Coverage of Autism Connectome Classifiers at Unseen Acquisition Sites.* International Conference on Computing and Artificial Intelligence for E-health Systems, NIT Goa.
- *Agent-Guided Pipeline Search for fMRI Task Decoding: A Simulation-Validated Framework and Real-Data Evaluation Protocol.* IEEE INDICON 2026, Chennai.
- *The Limits of Cost-Aware Conformal Routing for Reliable Waste Sorting.* IEEE CICT 2026, IIITDM Kurnool.

**Published**

- *Development of explainable machine intelligence models for heart sound abnormality detection.* Indonesian Journal of Electrical Engineering and Computer Science, 2024.
- *Classification of cognitive states using clustering-split time series framework.* Computer Assisted Methods in Engineering and Science, 2024.
- *Classification of cognitive state using task-specific connectivity features.* Engineering, Technology & Applied Science Research, 2023.
- *Causal connectivity based classification of functional MRI data.* IEEE INDICON, 2021.

[Full list on Google Scholar](https://scholar.google.com/citations?user=P7l0TlkAAAAJ&hl=en)

---

# 🏆 Student Mentoring

Teams I guided have won:

- 1st prize, semifinal round, National Level Amaravati Quantum Valley Hackathon 2025
- 2nd prize, AP Space Summit Rocketry Challenge 2026
