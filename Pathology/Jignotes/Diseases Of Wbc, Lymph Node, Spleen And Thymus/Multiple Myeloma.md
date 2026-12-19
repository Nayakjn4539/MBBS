---
id: 139f9363-c38a-4574-805b-f4053192f31a
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 463
---
# Multiple Myeloma

### Etiopathogenesis and Molecular Genetics

Multiple Myeloma is a multifocal malignant proliferation of plasma cells derived from a single clone (monoclonal) of B-cell lineage. The neoplastic plasma cells primarily infiltrate the bone marrow and produce excessive amounts of a single type of immunoglobulin or its fragments. 

**Genetic Alterations**
*   **Chromosomal Translocations:** Frequent rearrangements involve the IGH locus on chromosome 14q32. Common partners include:
    *   t(11;14)(q13;q32) involving cyclin D1 
    *   t(4;14)(p16;q32) involving cyclin D3
*   **Deletions:** Deletion of 13q and 17p (involving the TP53 tumor suppressor gene, associated with a very poor prognosis).
*   **Oncogene Mutations:** Overexpression or mutations in MYC (seen in late-stage, highly aggressive forms) and RAS oncogenes.
*   **Signaling Pathways:** Mutations involving components of the NF-κB pathway, which heavily supports B-cell and plasma cell survival.

**Role of the Bone Marrow Microenvironment**
1.  **Adhesion:** Cell-surface adhesion molecules bind the malignant myeloma cells to bone marrow stromal cells and the [[Pathogenesis of Atherosclerosis|extracellular matrix]].
2.  **Cytokine Release:** This binding triggers the production of several vital cytokines, most notably Interleukin-6 (**[[Cytokines|IL-6]]**), which is the major growth and survival factor for plasma cells. 
3.  **Bone Destruction:** The neoplastic cells produce or induce stromal cells to secrete RANK ligand (RANKL) and macrophage inhibitory factor-1α (MIP-1α). This leads to potent osteoclast activation and inhibition of osteoblasts, resulting in severe [[bone resorption]] and characteristic osteolytic lesions.

> [!warning] Diagram Alert
> Pathogenesis of Multiple Myeloma showing interaction of malignant plasma cells with bone marrow stroma, subsequent IL-6 release promoting tumor survival, and upregulation of RANKL leading to intense osteoclast activation and bone destruction.

# Pre-Cancerous Lesions in Multiple Myeloma

Multiple myeloma is a malignant proliferation of monoclonal plasma cells in the bone marrow. However, it does not develop _de novo_. The progression to active, symptomatic multiple myeloma operates on a clinical and biological spectrum, beginning with recognized pre-cancerous (premalignant) or asymptomatic conditions.

These precursor lesions are distinguished from active multiple myeloma primarily by the **absence of end-organ damage**, classically remembered by the **CRAB** mnemonic:

- **C**alcium elevation (hypercalcemia)
- **R**enal insufficiency
- **A**nemia
- **B**one lesions (lytic or "punched-out" lesions)

> [!Warning] Diagram Alert:
> Flowchart illustrating the progression from normal plasma cells to MGUS, then to Smoldering Multiple Myeloma, and finally to active Multiple Myeloma, highlighting the specific thresholds of M-protein levels, bone marrow plasma cell percentages, and the onset of CRAB symptoms.
```mermaid
flowchart TD
    NPC["Normal Plasma Cells"] -->|Clonal proliferation| MGUS

    MGUS["MGUS<br>(Monoclonal Gammopathy of Undetermined Significance)"]
    MGUS --- MGUS_Details["• Serum M-protein < 3 g/dL (< 30 g/L)<br>• Bone marrow plasma cells < 10%<br>• No CRAB symptoms or end-organ damage"]

    MGUS -->|"Progression (1% per year)"| SMM

    SMM["Smoldering Multiple Myeloma<br>(Asymptomatic Myeloma)"]
    SMM --- SMM_Details["• Serum M-protein ≥ 3 g/dL (≥ 30 g/L)<br>  OR Urinary M-protein ≥ 500 mg/24h<br>• Bone marrow plasma cells 10–60%<br>• No CRAB symptoms or end-organ damage"]

    SMM -->|"Progression(10% per year for first 5 years)"| AMM

    AMM["Active Multiple Myeloma<br>(Symptomatic)"]
    AMM --- AMM_Details["• Clonal bone marrow plasma cells ≥ 10%<br>  OR biopsy-proven plasmacytoma<br>• Onset of CRAB symptoms / End-organ damage:<br>  - C: Calcium elevation (> 11 mg/dL)<br>  - R: Renal insufficiency (Creatinine > 2 mg/dL or CrCl < 40 mL/min)<br>  - A: Anemia (Hemoglobin < 10 g/dL)<br>  - B: Bone lesions (≥ 1 osteolytic lesion)<br>• OR Biomarkers of malignancy (e.g., marrow plasma cells ≥ 60%)"]

    classDef mainNode fill:#d4e157,stroke:#333,stroke-width:2px,font-weight:bold;
    classDef detailNode fill:#fcfcbf,stroke:#999,stroke-width:1px,text-align:left;

    class NPC,MGUS,SMM,AMM mainNode;
    class MGUS_Details,SMM_Details,AMM_Details detailNode;
```

## 1. [[Monoclonal Gammopathy of Undetermined Significance]] (MGUS)

MGUS is the most common plasma cell dyscrasia and represents the earliest pre-cancerous stage of multiple myeloma. By definition, all cases of multiple myeloma are preceded by an MGUS stage, although not all MGUS patients will progress to multiple myeloma.

### Diagnostic Criteria

To formally diagnose MGUS, the following criteria must _all_ be met:

- **Serum Monoclonal (M) Protein:** < 3 g/dL (30 g/L) (non-IgM type).
- **Bone Marrow Plasma Cells:** < 10% clonal plasma cells in the bone marrow.
- **End-Organ Damage:** Complete absence of myeloma-defining events (CRAB criteria) or amyloidosis attributable to the plasma cell disorder.
- **Other Disorders:** No evidence of other B-cell proliferative disorders.

### Epidemiology and Progression Risk

- **Prevalence:** MGUS is highly prevalent in the aging population, affecting approximately 1% to 3% of individuals over the age of 50, and up to 5% to 10% of individuals older than 70 to 75 years.
- **Rate of Progression:** The overall risk of progression to symptomatic multiple myeloma or another plasma cell neoplasm is approximately 1% per year.
- **High-Risk Features:** The risk of progression is heightened by three specific features:
    1. Non-IgG subtype (e.g., IgA or IgD).
    2. Abnormal ratio of serum free light chains ($\kappa/\lambda$).
    3. Serum M protein level > 1.5 g/dL (15 g/L). _If all three high-risk features are present, the patient has a 60% chance of progressing to multiple myeloma over 20 years. If none are present, the 20-year progression risk is only 5%_.

### Clinical Management

- **Observation:** No specific therapeutic intervention or chemotherapy is indicated for MGUS.
- **Monitoring:** Patients require lifelong, periodic follow-up. Low-risk patients may be monitored annually or less frequently, while high-risk MGUS patients should undergo a complete blood count, serum protein electrophoresis, and renal/calcium panel every 6 months.

---

## 2. [[Smoldering Multiple Myeloma]] (SMM)

Smoldering Multiple Myeloma, also known as _asymptomatic myeloma_, defines a middle ground between MGUS and active multiple myeloma. The tumor burden is higher than in MGUS, but the patient remains entirely asymptomatic without target-organ damage.

### Diagnostic Criteria

To diagnose SMM, _both_ of the following criteria must be met:

- **M Protein and/or Plasma Cells:**
    - Serum M protein $\ge$ 3 g/dL (30 g/L) (IgG or IgA) _OR_ urinary monoclonal protein $\ge$ 500 mg per 24 hours.
    - _AND/OR_ clonal bone marrow plasma cells between 10% and 60%.
- **End-Organ Damage:** Strict absence of myeloma-defining events (no CRAB features) and no amyloidosis.

### Progression Risk

- **Rate of Progression:** The risk of progression to active multiple myeloma is significantly higher than MGUS. Approximately 75% of patients will progress to active multiple myeloma within a 15-year period.
- **High-Risk SMM:** Patients with a bone marrow plasmacytosis > 10%, an abnormal free light chain ratio, and a serum M protein > 3 g/dL have a 76% chance of progressing to multiple myeloma within 5 years.

### Clinical Management

- **Standard Approach:** Like MGUS, the traditional approach has been close clinical observation without immediate cytotoxic therapy, as premature treatment exposes the patient to toxicities without proven survival benefits.
- **High-Risk Intervention:** Recent trials suggest that early intervention with immunomodulatory drugs (e.g., lenalidomide) and dexamethasone may prevent or delay progression to active disease in patients specifically identified as having _high-risk_ SMM.

---

## 3. Solitary Plasmacytoma

A solitary plasmacytoma is an infrequent variant of a plasma cell neoplasm (accounting for 3% to 5% of cases) characterized by a single, isolated tumor mass of monoclonal plasma cells, without systemic bone marrow involvement.

### Types of Solitary Plasmacytoma

1. **Solitary Osseous Plasmacytoma (Bone):** A single lytic lesion arising within the medullary cavity of a bone (frequently the vertebral column, ribs, skull, or pelvis).
2. **Extraosseous (Extramedullary) Plasmacytoma:** A plasma cell tumor arising in soft tissues, most commonly involving the submucosal lymphoid tissue of the upper respiratory tract (nasopharynx, paranasal sinuses, or larynx).

### Diagnostic Criteria

The diagnosis strictly relies on proving the localized nature of the disease:

- **Biopsy:** Biopsy-proven solitary lesion of bone or soft tissue demonstrating clonal plasma cells.
- **Bone Marrow:** Normal bone marrow aspirate and biopsy with _no_ evidence of clonal plasma cells.
- **Imaging:** Normal skeletal survey and MRI (or CT) of the spine and pelvis (excluding the primary solitary lesion).
- **End-Organ Damage:** Absence of CRAB criteria attributable to a systemic plasma cell proliferative disorder.

### Progression Risk and Management

- **Osseous Plasmacytoma:** Almost inevitably progresses to full-blown multiple myeloma, although this progression can take 10 to 20 years.
- **Extraosseous Plasmacytoma:** Carries a much better prognosis. These rarely progress to systemic multiple myeloma and are frequently cured completely by local surgical resection or localized radiotherapy.
- **Treatment:** Both osseous and extraosseous solitary plasmacytomas are highly responsive to localized radiation therapy (typically around 40 Gy). Systemic chemotherapy is generally reserved for cases that eventually evolve into active multiple myeloma.

---

### Summary Table of Plasma Cell Precursor Lesions

| Diagnostic Feature           | MGUS     | Smoldering Myeloma | Solitary Plasmacytoma   | Active Multiple Myeloma    |
| :--------------------------- | :------- | :----------------- | :---------------------- | :------------------------- |
| **Serum M-Protein**          | < 3 g/dL | $\ge$ 3 g/dL       | Variable (often absent) | Present (usually > 3 g/dL) |
| **Bone Marrow Plasma Cells** | < 10%    | 10% - 60%          | Normal (0%)             | $\ge$ 10% (often > 30%)    |
| **CRAB Symptoms**            | Absent   | Absent             | Absent                  | **Present**                |
| **Focal Tumors**             | None     | None               | Single isolated mass    | Multiple lytic lesions     |

### Clinical Features

The clinical manifestations of Multiple Myeloma predominantly result from the infiltration of the bone marrow and the secretion of excessive monoclonal immunoglobulins. 

**Mnemonic for Clinical Presentation: CRAB**
*   **C** - **[[Hypercalcemia]]**: Caused by extensive bone resorption via osteoclast activation. Leads to confusion, weakness, lethargy, and contributes to renal failure.
*   **R** - **[[Acute renal failure|Renal Failure]] (Myeloma Nephropathy)**: Occurs in about 25-50% of patients. It is mainly due to the filtration of toxic free light chains (Bence Jones proteins) which combine with Tamm-Horsfall proteins to form large tubular casts that obstruct and damage the distal convoluted tubules. 
*   **A** - **[[Definition and Classification of Anemia|Anemia]]**: Typically a normocytic normochromic anemia resulting from the physical replacement of normal marrow by tumor cells (myelophthisis) and cytokine-mediated inhibition of normal [[erythropoiesis]].
*   **B** - **Bone Pain**: The most common presenting symptom. Involves the axial skeleton (back, ribs, skull, pelvis) and is frequently associated with pathologic fractures and compressive myelopathy (e.g., spinal cord compression).

**Other Significant Clinical Findings**
*   **Susceptibility to Infections:** Due to severe hypogammaglobulinemia (the production of normal, functional antibodies is deeply suppressed). Bacterial pneumonias and pyelonephritis are leading causes of death.
*   **Hyperviscosity Syndrome:** Excessive production and aggregation of monoclonal proteins (especially IgA or IgG3) lead to sluggish blood flow, presenting as headache, visual disturbances, and retinal hemorrhages.
*   **Systemic AL Amyloidosis:** Develops in 5-15% of patients due to the tissue deposition of insoluble fibrillar aggregates of immunoglobulin light chains.
*   **Radiculopathy:** Nerve Root compression. It primarily stems from vertebral body collapse, pathologic fractures, epidural plasmacytomas, or foraminal stenosis.

### Morphologic Features

**Osseous (Bone) Lesions**
*   **Radiology:** Demonstrates classical punched-out osteolytic lesions (1 to 4 cm in diameter) primarily in the skull (calvaria), vertebral column, ribs, and pelvis.
*   **Gross:** The normal marrow is replaced by soft, gelatinous, reddish-grey tumor masses.

**Bone Marrow Findings**
*   **Cellularity:** Usually hypercellular with >10% clonal plasma cells (often replacing 30-100% of the marrow space).
*   **Cytology:** Plasma cells vary from normal-appearing to highly bizarre, anaplastic forms. Characteristic features and cellular variants include:
    *   **Flame cells:** Plasma cells with fiery red cytoplasm.
    *   **Mott cells:** Cells containing multiple spherical blue cytoplasmic droplets resembling a cluster of grapes.
    *   **Russell bodies:** Eosinophilic, PAS-positive cytoplasmic inclusions containing accumulated immunoglobulins.
    *   **Dutcher bodies:** PAS-positive intranuclear inclusion bodies representing invaginated cytoplasmic immunoglobulins.

**Peripheral Blood**
*   **Rouleaux formation**: Red blood cells stick together in a "stack of coins" appearance due to the high levels of circulating [[immunoglobulins]] neutralizing the negative surface charge of erythrocytes.
*   Leukoerythroblastic reaction and circulating atypical plasma cells may be seen. If plasma cells in the blood exceed 2000/mm³, it is classified as plasma cell leukemia.

> [!warning] Diagram Alert
> Peripheral blood smear illustrating marked Rouleaux formation (red blood cells stacked like coins) alongside a background of bluish proteinaceous plasma.

### Laboratory Diagnosis

| Category                          | Diagnostic Finding                                                                                                                                                                                                          |
| :-------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Protein Electrophoresis**       | Demonstration of a tall, narrow peak known as an **M-protein spike** (M band) in the gamma globulin region on serum protein electrophoresis (SPEP) or urine protein electrophoresis. Immunoparesis.                         |
| **Immunofixation**                | Used to confirm and identify the specific type of monoclonal heavy and light chain. Most common is **IgG** (55%), followed by **IgA** (25%).                                                                                |
| **Urine Analysis**                | Detection of **Bence Jones proteinuria** (excess free kappa or lambda light chains). *Special property:* These proteins precipitate when the urine is heated to 40-60°C, dissolve at 100°C, and reprecipitate upon cooling. |
| **Biochemistry**                  | Elevated blood urea nitrogen (BUN) and serum creatinine. Elevated serum calcium. Elevated **Serum β2-microglobulin** (an important prognostic marker indicating poor survival). Decreased albumin.                          |
| **Hematology**                    | Decreased Hemoglobin (anemia), elevated [[ESR\|erythrocyte sedimentation rate]] (ESR) due to hyperglobulinemia.                                                                                                             |
| **Bone Marrow Aspiration/Biopsy** | Confirms $\ge$ 10% monoclonal plasma cells expressing surface markers **CD138** (Syndecan-1), CD38, and CD56.                                                                                                               |

### Diagnostic Criteria (Updated IMWG Criteria)

A confirmed diagnosis of Multiple Myeloma requires the presence of **Clonal bone marrow plasma cells $\ge$ 10%** OR a tissue biopsy-proven **plasmacytoma**, PLUS at least ONE of the following:

**Myeloma-Defining Events (End-Organ Damage):**
1.  **Hypercalcemia**: Serum calcium > 1 mg/dL higher than the upper limit of normal or > 11 mg/dL.
2.  **Renal Insufficiency**: Creatinine clearance < 40 mL/minute or serum creatinine > 2 mg/dL.
3.  **Anemia**: Hemoglobin value > 2 g/dL below the lower limit of normal or strictly < 10 g/dL.
4.  **Bone Lesions**: One or more osteolytic lesions on skeletal radiography, CT, or PET/CT.

**OR $\ge$ 1 Biomarker of Malignancy (SLiM Criteria):**
1.  Clonal bone marrow plasma cells percentage $\ge$ 60%.
2.  Involved to uninvolved serum free light chain ratio $\ge$ 100 and concentration $\geq10mg/dl$
3.  Presence of > 1 focal bone lesion on MRI.

## Management and Treatment of Multiple Myeloma
The primary goals are to achieve a deep reduction in the tumor burden, control symptoms, improve quality of life, and prolong survival.


```mermaid
graph TD
    A[Diagnosis: Clonal Plasma Cells + MDE/CRAB] --> B{Symptomatic?}
    B -- No --> C[Smoldering Myeloma: Observe / Clinical Trial]
    C --> |Progression to MDE| A
    B -- Yes --> D{Transplant Eligible? <br> Age < 70, Good Performance Status}
    D -- Yes --> E[Induction Therapy: 3-4 Drugs <br> e.g., RVD, VCD, Dara-RVD <br> *Avoid Melphalan*]
    E --> F[High-Dose Therapy HDT <br> & Autologous Stem Cell Transplant ASCT]
    F --> G[Consolidation / Maintenance <br> e.g., Lenalidomide]
    D -- No --> H[Induction Therapy: Modified Dosing <br> e.g., RVD-lite, VMP, Dara-RD]
    H --> I[Maintenance Therapy <br> e.g., Continuous Therapy until progression]
    G --> J{Disease Relapse / Progression}
    I --> J
    J --> K[Salvage Therapy / Alternate Regimens <br> Carfilzomib, Pomalidomide, Daratumumab, CAR-T]
    K --> |Subsequent Relapse| K
```

### 1. Asymptomatic vs. Symptomatic Disease

Not all plasma cell dyscrasias require immediate systemic therapy.

- **Monoclonal Gammopathy of Undetermined Significance (MGUS):** No specific intervention is indicated. Patients require periodic monitoring (e.g., serum protein electrophoresis, complete blood count, and renal function tests every 6 months for high-risk patients) to detect potential progression to MM.
- **Smoldering Multiple Myeloma (SMM):** Patients typically remain asymptomatic and undergo watchful waiting. However, high-risk SMM may warrant early intervention (e.g., with lenalidomide and dexamethasone) in clinical trial settings to prevent progression to active disease.
- **Solitary Plasmacytoma (Bone or Extramedullary):** Local radiation therapy (typically around 40 Gy) is the treatment of choice and often provides prolonged disease-free survival.
- **Symptomatic Multiple Myeloma:** Requires immediate, multi-agent systemic therapy and supportive care.

> **Mnemonic for initiating treatment in Symptomatic MM:** Remember the **CRAB** criteria! Treatment is mandated when there is evidence of end-organ damage: 
> **C** - **C**alcium elevation (Hypercalcemia) 
> **R** - **R**enal insufficiency 
> **A** - **A**nemia 
> **B** - **B**one lesions (Lytic lesions or severe osteoporosis)

---

### 2. Systemic Therapy for Symptomatic Multiple Myeloma

Therapy for active MM is divided into several phases: _Induction_, _Consolidation (High-Dose Therapy & Transplant)_, _Maintenance_, and _Relapse Management_. Patient stratification primarily depends on their eligibility for High-Dose Therapy (HDT) with Autologous Stem Cell Transplantation (ASCT).

#### A. Transplant-Eligible Patients

Patients who are biologically fit (usually $< 70$ years old without severe cardiopulmonary comorbidities) undergo intense induction to cytoreduce the tumor, followed by stem cell harvest.

- **Crucial Rule during Induction:** **Alkylating agents (e.g., oral melphalan) MUST be avoided** as they permanently damage hematopoietic stem cells and compromise the harvest. Furthermore, if lenalidomide is used, stem cells should be collected within 6 months to prevent harvest failure.
- **Standard Induction Regimens:** Typically, a 3-drug or 4-drug combination is given for 4 to 6 cycles.
    - **RVD:** Lenalidomide, Bortezomib, Dexamethasone (Standard of care, achieving close to 100% response rates).
    - **VTD:** Bortezomib, Thalidomide, Dexamethasone.
    - **VCD:** Bortezomib, Cyclophosphamide, Dexamethasone.
    - **Quadruple Therapy:** The addition of the anti-CD38 monoclonal antibody **Daratumumab** (e.g., Dara-RVD or Dara-VTD) promotes deeper cytoreduction.
- **High-Dose Therapy (HDT) and ASCT:** After induction, patients receive high-dose melphalan followed by an infusion of their own previously harvested stem cells. ASCT increases complete response (CR) rates by 25-40% and significantly prolongs both progression-free survival (PFS) and overall survival (OS).

#### B. Transplant-Ineligible Patients

For elderly or frail patients, the goal is maximum tumor suppression with minimized toxicity. Regimens are dose-modified and may safely include alkylating agents since stem cell preservation is not a priority.

- **Rd:** Lenalidomide + low-dose Dexamethasone, often paired with Daratumumab (**DaRD**).
- **RVD-lite:** A modified, lower-dose, and extended-schedule version of the standard RVD protocol.
- **VMP:** Bortezomib, Melphalan, Prednisone.
- **MPT:** Melphalan, Prednisone, Thalidomide.

#### C. Maintenance Therapy

Following induction and/or ASCT, long-term maintenance is utilized to prevent relapse.

- **Lenalidomide** is the standard maintenance agent. It significantly prolongs PFS and OS. _Note: There is a slightly increased risk of secondary primary malignancies with prolonged use, but survival benefits strongly outweigh this risk_.
- **Bortezomib or Ixazomib** may be used in patients presenting with high-risk cytogenetic features (e.g., del17p).

---

### 3. Management of Relapsed and Refractory Multiple Myeloma (RRMM)

Myeloma eventually relapses in the vast majority of patients. When standard first-line drugs fail, the disease is deemed refractory, requiring novel mechanisms of action.

|Drug Class|Specific Agents|Mechanism of Action / Clinical Notes|
|:--|:--|:--|
|**Next-Gen Proteasome Inhibitors**|Carfilzomib, Ixazomib|Binds proteasomes, preventing degradation of pro-apoptotic proteins. Ixazomib is orally bioavailable.|
|**Next-Gen IMiDs**|Pomalidomide|Effective even in patients who are refractory to lenalidomide and bortezomib.|
|**Monoclonal Antibodies (mAbs)**|Daratumumab, Isatuximab|Targets **CD38** on plasma cells, inducing lysis via complement and antibody-dependent cellular cytotoxicity (ADCC).|
||Elotuzumab|Targets **SLAMF7**; activates Natural Killer (NK) cells to attack myeloma cells.|
||Tafasitamab|Targets **CD19** on B-cell lineage; occasionally used off-label or in trials.|
|**Nuclear Export Inhibitors**|Selinexor|First-in-class inhibitor of Exportin 1 (XPO1), causing nuclear retention of tumor suppressor proteins. Used in highly refractory disease.|
|**HDAC Inhibitors**|Panobinostat|Histone deacetylase inhibitor; alters gene transcription. Often combined with bortezomib.|
|**Peptide-Drug Conjugates**|Melflufen|Highly lipophilic alkylating agent that exploits high aminopeptidase activity in myeloma cells.|
|**Antibody-Drug Conjugates (ADC)**|Belantamab mafodotin|Targets **BCMA** (B-Cell Maturation Antigen). Delivers auristatin directly to tumor cells. _Adverse effect alert: severe corneal toxicity/keratopathy_.|
|**CAR-T Cell Therapy**|Idecabtagene vicleucel (Ide-cel)|Genetically engineered T-cells targeting **BCMA**. Used after $\ge$ 4 prior lines of therapy. _High risk of Cytokine Release Syndrome (CRS) and neurotoxicity_.|

---

### 4. Aggressive Supportive Care

Treating the complications of Multiple Myeloma is just as critical as cytoreductive therapy. Supportive treatments target the sequelae of bone destruction, renal failure, and profound immunosuppression.

#### A. Skeletal Management (Bone Lesions and Pain)

Myeloma cells produce osteoclast activating factors, leading to severe lytic lesions.

- **Bisphosphonates:** Intravenous **Pamidronate** or **Zoledronic acid** should be given monthly (or every 3 months for stable disease) to inhibit osteoclast-mediated bone resorption, control pain, and prevent fractures.
- **RANK-L Inhibitor:** **Denosumab** is highly effective at preventing skeletal-related events.
- **Caution:** Both classes carry a risk of **osteonecrosis of the jaw (ONJ)**. All patients require comprehensive dental evaluations prior to initiating therapy.
- **Surgical Intervention:** Percutaneous vertebroplasty or kyphoplasty (injecting acrylic cement into collapsed vertebrae) can provide rapid pain relief and spinal stability. Cord compression mandates emergency MRI, high-dose corticosteroids, and localized radiotherapy or surgical decompression.

#### B. Hypercalcemia of Malignancy

Due to massive bone resorption, calcium floods the systemic circulation causing lethargy, constipation, and arrhythmias.

- **Immediate Treatment:** Aggressive IV hydration (isotonic saline) to force natriuresis.
- **Pharmacotherapy:** IV bisphosphonates (Zoledronate) reduce calcium effectively over 2-5 days. Concomitant loop diuretics (furosemide) are used _only_ after proper volume expansion.
- **Corticosteroids:** Dexamethasone or prednisone is highly effective at controlling hypercalcemia in myeloma.

#### C. Renal Failure (Myeloma Kidney)

Renal insufficiency affects up to 50% of patients and is primarily driven by Bence Jones proteinuria (light chains toxic to the renal tubules forming obstructive casts), hypercalcemia, and hyperuricemia.

- A classic laboratory finding in myeloma is a decreased anion gap due to the cationic properties of the monoclonal M protein. $$ \text{Anion Gap} = \text{Na}^+ - (\text{Cl}^- + \text{HCO}_3^-) $$
- **Prevention & Treatment:** Vigorous hydration is required to maintain high urine output.
- **Plasmapheresis:** Can rapidly clear circulating light chains, though its long-term benefit for reversing renal failure remains debated.
- **Avoid Nephrotoxins:** Strict avoidance of NSAIDs and IV iodinated contrast dyes.

#### D. Infection Prophylaxis

Myeloma causes functional hypogammaglobulinemia, leaving patients highly susceptible to encapsulated bacteria (e.g., _S. pneumoniae_, _K. pneumoniae_).

- **Vaccination:** Ensure patients receive the pneumococcal conjugate vaccine.
- **IVIG:** Prophylactic intravenous immunoglobulin is recommended for patients suffering from recurrent, severe bacterial infections.
- **Antiviral Prophylaxis:** Routine use of Acyclovir or Valacyclovir is mandatory for patients receiving **Bortezomib** to prevent Herpes Zoster (shingles) reactivation.

#### E. Hematologic & Vascular Complications

- **Anemia:** Most patients experience normocytic, normochromic anemia due to marrow replacement (myelophthisis) and renal dysfunction. Treat with recombinant Erythropoietin (EPO) alongside iron/folate/B12 supplementation if deficiencies are present.
- **Hyperviscosity Syndrome:** Common with high levels of IgM or IgG3 paraproteins. Symptoms include blurred vision, epistaxis, vertigo, and coma. Treat with emergency **plasmapheresis** to mechanically remove paraproteins.
- **Thrombosis Risk:** Regimens combining IMiDs (Lenalidomide, Thalidomide, Pomalidomide) with high-dose Dexamethasone significantly increase the risk of deep vein thrombosis (DVT). Routine prophylaxis with **aspirin**, low-molecular-weight heparin (LMWH), or warfarin is strictly indicated.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
