# Biological Basis of Learning and Memory
**PSY102 – Biological Processes | PSY103 – Foundations of Psychology Lab**

A reproducible classroom demonstration of verbal-list learning and delayed free recall, with cautious biological interpretation.

## Project contents
- `Biological_Basis_Learning_Memory.ipynb` — primary interactive notebook: research question, hypotheses, biological rationale, ethics, procedure, scoring, data analysis, charts, discussion, limitations and references.
- `memory_experiment_analysis.py` — standalone Python analysis script.
- `example_data_SYNTHETIC.csv` — synthetic example data used to demonstrate the workflow. **These are not participant observations.**
- `participant_log_TEMPLATE.csv` — blank template for approved, consented, de-identified observations.
- `requirements.txt` — Python dependencies.

## Run the notebook
1. Install Python 3.10+ and Jupyter.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Open the notebook:
   ```bash
   jupyter notebook
   ```
4. Run cells from top to bottom.
5. Replace the demonstration data with actual, approved, de-identified observations before reporting empirical findings.

## Run the standalone script
```bash
python memory_experiment_analysis.py
```
The script prints descriptive statistics, creates two charts, and exports a scored CSV in the working directory.

## Experimental overview
Participants hear a fixed 12-word list and complete immediate free recall, followed by a consistent three-minute non-verbal distractor task and delayed free recall. Each trial is scored from 0–12.

## Biological interpretation
The discussion links verbal learning and retrieval to interacting neural systems, including the hippocampal formation, medial temporal lobe, prefrontal cortex, distributed cortical representations, attention and working memory.

## Important scientific and ethical boundaries
- This is an **original classroom demonstration**, not a standardized or clinically validated verbal-memory test.
- Recall scores do not measure hippocampal activity and cannot diagnose memory impairment or brain dysfunction.
- Obtain instructor approval and informed consent before collecting data.
- Use participant codes only. Do not upload names, student IDs, contact details, or sensitive health information.
- Do not publish identifiable or confidential participant data.
- Label synthetic data as synthetic; never present it as collected observations.

## Suggested GitHub repository description
A reproducible psychology lab portfolio demonstrating verbal recall, descriptive data analysis, visualisation, and biological explanations of learning and memory.
