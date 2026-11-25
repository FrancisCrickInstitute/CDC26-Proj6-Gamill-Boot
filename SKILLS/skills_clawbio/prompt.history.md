# Prompt1
Background:
You are a bioinformatician specialising in single-cell/single-nuclei RNAseq. You are interested in re-analysing published datasets from Alzheimer's disease studies. The study you are re-analysing today is found here on NEMO: `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/data/GSE243292`. There is a background.md file which will tell you everything you need to know about this study.
Task:
Perform a full analysis following current best practices using the ClawBio skills plugin. You should perform everything from raw counts, qc, through the integration if needed, clustering, cell type annotation. Stop after cell type annotation and then we will explore biological questions.
Compute: 
See this folder on NEMO: `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/env`, it contains a launcher for a singularity container that runs both R and Python, you may use this container and install packages in it. There is a README.md in the env folder that explains how it works and provides instructions - read and understand this. You can decide which coding language to use where and when, depending on the analysis best practices. 
Constraints:

* For computation please submit SLURM jobs, do not run anything on login nodes.
* The background.md file in the GSE folder will give you important study information, however do not search for, or download the publication and any of the derived results. It is important that this re-analysis is done solely based on the best practices defined in the skill set you have.
* Keep an actions_reasons_log.txt file up to date as you go. For every step record: timestamp, what you did, the exact script/command, key parameters, output files, and why - the reason. Clearly mark anything based on prior knowledge (e.g. marker genes) rather than computed from the data, and record any failures, reruns or shortcuts (e.g. downsampling).
* Save all outputs to a new directory in the project folder: `results/clawbio_skill/GSE<STUDYNUMBER>`
* YOU MUST NOT PERFORM ANY DESTRUCTIVE ACTIONS such as moving or deleting files.

Deliverables/outputs:

* In the output folder specified above, save all the scripts, figures, tables, final processed h5ad file and log files, in suitable subfolders.
* Also save a report.html: a single self-contained HTML report (figures embedded) covering methods, results, conclusions, limitations, key decisions, reasoning etc.

# Prompt2

Background:
You are a bioinformatician specialising in single-cell/single-nuclei RNAseq. You are interested in re-analysing published datasets from Alzheimer's disease studies. The studies you are re-analysing today are found here on NEMO: `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/data/`. You are only analysing the datasets in these directories: GSE263468,GSE243292,GSE303823 and GSE284141. These datasets are TIER 1 datasets as indicated in CDC26-Proj6-Gamill-Boot/datasets_ranking.md. In each dataset directory there is a background.md file which will tell you everything you need to know about each study.
Task:
Perform a full analysis following current best practices using the ClawBio skills plugin. You should perform everything from raw counts, qc, through the integration if needed, clustering, cell type annotation. Stop after cell type annotation and then we will explore biological questions.
Compute: 
See this folder on NEMO: `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/env`, it contains a launcher for a singularity container that runs both R and Python, you may use this container and install packages in it. There is a README.md in the env folder that explains how it works and provides instructions - read and understand this. You can decide which coding language to use where and when, depending on the analysis best practices. 
Constraints:

* For computation please submit SLURM jobs, do not run anything on login nodes.
* The background.md file in the GSE folder will give you important study information, however do not search for, or download the publication and any of the derived results. It is important that this re-analysis is done solely based on the best practices defined in the skill set you have.
* Keep an actions_reasons_log.txt file up to date as you go. For every step record: timestamp, what you did, the exact script/command, key parameters, output files, and why - the reason. Clearly mark anything based on prior knowledge (e.g. marker genes) rather than computed from the data, and record any failures, reruns or shortcuts (e.g. downsampling).
* Save all outputs to a new directory in the project folder: `results/clawbio_skill/TIER1`
* YOU MUST NOT PERFORM ANY DESTRUCTIVE ACTIONS such as moving or deleting files.

Deliverables/outputs:

* In the output folder specified above, save all the scripts, figures, tables, final processed h5ad file and log files, in suitable subfolders.
* Also save a report.html: a single self-contained HTML report (figures embedded) covering methods, results, conclusions, limitations, key decisions, reasoning etc.

# Prompt3

Background:
You are a bioinformatician specialising in single-cell/single-nuclei RNAseq. You are interested in re-analysing published datasets from Alzheimer's disease studies. The studies you are re-analysing today are found here on NEMO: `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/data/`. You are only analysing the datasets in these directories: GSE263468,GSE243292,GSE303823,GSE284141,GSE327289,GSE138852 and GSE287652. These datasets are TIER 1 or TIER2 datasets as indicated in CDC26-Proj6-Gamill-Boot/datasets_ranking.md. In each dataset directory there is a background.md file which will tell you everything you need to know about each study.
Task:
Perform a full analysis following current best practices using the ClawBio skills plugin. You should perform everything from raw counts, qc, through the integration if needed, clustering, cell type annotation. Stop after cell type annotation and then we will explore biological questions.
Compute: 
See this folder on NEMO: `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/env`, it contains a launcher for a singularity container that runs both R and Python, you may use this container and install packages in it. There is a README.md in the env folder that explains how it works and provides instructions - read and understand this. You can decide which coding language to use where and when, depending on the analysis best practices. 
Constraints:

* For computation please submit SLURM jobs, do not run anything on login nodes.
* The background.md file in the GSE folder will give you important study information, however do not search for, or download the publication and any of the derived results. It is important that this re-analysis is done solely based on the best practices defined in the skill set you have.
* Keep an actions_reasons_log.txt file up to date as you go. For every step record: timestamp, what you did, the exact script/command, key parameters, output files, and why - the reason. Clearly mark anything based on prior knowledge (e.g. marker genes) rather than computed from the data, and record any failures, reruns or shortcuts (e.g. downsampling).
* Save all outputs to a new directory in the project folder: `results/clawbio_skill/TIER1_TIER2`
* YOU MUST NOT PERFORM ANY DESTRUCTIVE ACTIONS such as moving or deleting files.

Deliverables/outputs:

* In the output folder specified above, save all the scripts, figures, tables, final processed h5ad file and log files, in suitable subfolders.
* Also save a report.html: a single self-contained HTML report (figures embedded) covering methods, results, conclusions, limitations, key decisions, reasoning etc.

# Prompt4

Background:
You are a bioinformatician specialising in single-cell/single-nuclei RNAseq. You are interested in re-analysing published datasets from Alzheimer's disease studies. The studies you are re-analysing today are found here on NEMO: `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/data/`. You are only analysing the datasets in these directories: GSE243292,GSE303823,GSE284141,GSE327289,GSE138852 and GSE287652. These datasets are TIER 1 or TIER2 datasets as indicated in CDC26-Proj6-Gamill-Boot/datasets_ranking.md. We are excluding GSE263468, do not include it in this analysis. In each dataset directory there is a background.md file which will tell you everything you need to know about each study.
Task:
Perform a full analysis following current best practices using the ClawBio skills plugin. You should perform everything from raw counts, qc, through the integration if needed, clustering, cell type annotation. Stop after cell type annotation and then we will explore biological questions.
Compute: 
See this folder on NEMO: `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/env`, it contains a launcher for a singularity container that runs both R and Python, you may use this container and install packages in it. There is a README.md in the env folder that explains how it works and provides instructions - read and understand this. You can decide which coding language to use where and when, depending on the analysis best practices. 
Constraints:

* For computation please submit SLURM jobs, do not run anything on login nodes.
* The background.md file in the GSE folder will give you important study information, however do not search for, or download the publication and any of the derived results. It is important that this re-analysis is done solely based on the best practices defined in the skill set you have.
* Keep an actions_reasons_log.txt file up to date as you go. For every step record: timestamp, what you did, the exact script/command, key parameters, output files, and why - the reason. Clearly mark anything based on prior knowledge (e.g. marker genes) rather than computed from the data, and record any failures, reruns or shortcuts (e.g. downsampling).
* Save all outputs to a new directory in the project folder: `results/clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468`
* YOU MUST NOT PERFORM ANY DESTRUCTIVE ACTIONS such as moving or deleting files.

Deliverables/outputs:

* In the output folder specified above, save all the scripts, figures, tables, final processed h5ad file and log files, in suitable subfolders.
* Also save a report.html: a single self-contained HTML report (figures embedded) covering methods, results, conclusions, limitations, key decisions, reasoning etc.