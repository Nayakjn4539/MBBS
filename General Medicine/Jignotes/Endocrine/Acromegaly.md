---
status: pending
tags: []
subject: Endocrinology
topic: Pituitary
up: 2
---
# Acromegaly

- **Acromegaly** is an endocrine disorder resulting from the chronic hypersecretion of **[[Growth Hormone]] (GH)** in adults after the fusion of epiphyseal growth plates.
- It is characterized by progressive somatic overgrowth, enlargement of acral (peripheral) parts, facial coarsening, soft tissue hypertrophy, and multi-organ visceral involvement.
- **Acromegaly vs. [[Gigantism]]**:
    - **Gigantism**: Occurs when GH hypersecretion develops in childhood or adolescence **before epiphyseal closure**, resulting in excessive linear growth of long bones and giant stature.
    - **Acromegaly**: Occurs **after epiphyseal closure**, meaning long bones cannot increase in length; instead, bones thicken, flat bones expand, and soft tissues hypertrophy.
- **Peak Age of Presentation**: Typically presents in adults aged 30 to 50 years (peak incidence around 40–45 years) with an insidious onset, frequently leading to a diagnostic delay of 7 to 10 years.


---

#### Etiology 
The overproduction of Growth Hormone can be divided into pituitary and extra-pituitary origins:
```mermaid
flowchart LR
    %% Main Root Node
    A["Acromegaly Etiology"]

    %% Branch 1: Pituitary Causes
    A --> B["Pituitary Causes (>95%)"]
    subgraph Pituitary [" "]
        direction TB
        B1["Somatotroph Macroadenoma (>10 mm) [Most Common]"]
        B2["Somatotroph Microadenoma (<10 mm)"]
        B3["Mixed Somatomammotroph Adenoma (GH + Prolactin Co-secretion)"]
        B4["Plurihormonal Pituitary Adenoma"]
        B5["Pituitary Carcinoma (Extremely Rare)"]
    end
    B --> B1 & B2 & B3 & B4 & B5

    %% Branch 2: Extrapituitary Causes
    A --> C["Extrapituitary GH Secretion (<1%)"]
    subgraph Extrapituitary [" "]
        direction TB
        C1["Ectopic Pituitary Adenoma (Sphenoid / Parapharyngeal)"]
        C2["Extrapituitary Tumors (Pancreatic Islet, Lymphoma)"]
    end
    C --> C1 & C2

    %% Branch 3: GHRH-Mediated Excess
    A --> D["GHRH-Mediated Excess (<1%)"]
    subgraph GHRH [" "]
        direction TB
        D1["Central / Hypothalamic (Hamartoma, Ganglioneuroma)"]
        D2["Peripheral / Ectopic NETs (Bronchial Carcinoid, Pancreatic NET, Medullary Thyroid Carcinoma, SCLC)"]
    end
    D --> D1 & D2

    %% Clean styling to hide the subgraph borders
    style Pituitary fill:none,stroke:none
    style Extrapituitary fill:none,stroke:none
    style GHRH fill:none,stroke:none
```
### Primary Pituitary Causes
1. **GH-Secreting Somatotroph Adenoma**: Accounts for $>95\%$ of all cases. Most are macroadenomas ($>10\text{ mm}$ in diameter) at the time of clinical presentation.
    - _Densely Granulated_^[![# Densely Granulated GH-Secreting Somatotroph Adenoma|306](https://i.pinimg.com/1200x/9e/a4/28/9ea428a678ff9a8c2e28d7024e3b8dc0.jpg)]: Slow-growing, favorable surgical outcome. #marrow
    - _Sparsely Granulated_^[![sparsely granulated pituitary adenoma|307](https://i.pinimg.com/1200x/9c/41/01/9c4101938c0580a45452045d57b10d85.jpg)]: More aggressive, larger, less favorable response to standard therapies. #marrow
2. **Mixed Somatomammotroph / Mammosomatotroph Adenomas**: Co-secrete GH and Prolactin (PRL) in 20% to 40% of cases.
3. **Plurihormonal Adenomas**: Secrete GH alongside ACTH, TSH, or glycoprotein $\alpha$-subunits.

### Familial & Genetic Syndromes
Acromegaly can occur as part of hereditary neuroendocrine syndromes, particularly when presenting under 20–30 years of age:
- **[[Multiple Endocrine Neoplasia Type 1]] (MEN-1)**: Autosomal dominant inactivating mutation in _MEN1_ gene (menin) on chromosome 11q13; associated with parathyroid, pancreatic NETs, and pituitary adenomas.
- **McCune-Albright Syndrome**: Somatic mosaic activating mutation^[The code for $G_s\alpha$ lives on the **_GNAS1_ gene** (Chromosome 20q13). When a mutation occurs at highly conserved codons (usually **Arg201** or **Gln227**), the protein breaks. this leads to gain of function mutations. The mutation **destroys the intrinsic GTPase activity** of $G_s\alpha$. The protein _cannot_ hydrolyze GTP back to GDP. It gets **permanently locked in the "ON" position**, constitutively firing cAMP and PKA cascades even when there is zero hormone stimulus. This mutation is post zygotic, hence it is somatic and Because it is somatic, the patient grows up as a **mosaic genetic mixture** some tissues have the mutated _GNAS1_ gene, while others are completely normal] in $G_s\alpha$ (_GNAS1_ gene); triad of polyostotic fibrous dysplasia, café-au-lait skin macules, and precocious puberty / hyperfunctioning endocrinopathies.
- **Carney Complex**: Autosomal dominant disorder (_PRKAR1A_^[protein kinase cAMP-dependent type I regulatory subunit alpha] mutation); spotty skin pigmentation, cardiac myxomas, schwannomas, and GH-secreting adenomas.
- **Familial Isolated Pituitary Adenoma (FIPA)**: Associated with germline _AIP_ (Aryl hydrocarbon receptor-interacting protein) mutations; often presents as large, aggressive somatotropinomas or gigantism in young patients.

### Ectopic Causes
- **Ectopic GHRH Secretion**: Secreted by bronchial carcinoids (most common ectopic cause), pancreatic neuroendocrine tumors, small cell lung cancer (SCLC), medullary thyroid carcinoma, or hypothalamic hamartomas. Causes diffuse somatotroph hyperplasia and pituitary enlargement.
- **Ectopic GH Secretion**: Very rare ($<1\%$), arising from lymphoma, pancreatic, or lung tumors.
---
### 3. Pathophysiology & Molecular Mechanisms
#### Molecular Signaling & $gsp$ Oncogene
- Hypothalamic **GHRH** binds to $G_s\alpha$-protein-coupled receptors on pituitary somatotropes, raising intracellular cyclic AMP ($\text{cAMP}$) to trigger GH synthesis and cell proliferation.
- In approximately 35% to 40% of sporadic GH-secreting adenomas, a point mutation in the _GNAS1_ gene (the $gsp$ oncogene) eliminates the intrinsic GTPase activity of the $G_s\alpha$ subunit^[When **GNAS1** is mutated and its **GTPase activity is lost**, GTP **remains permanently utilized and bound**. Because the enzyme can no longer break GTP down into GDP, the molecular switch gets jammed in the **"ON"** position]. This results in constitutive, unregulated $\text{cAMP}$ generation, persistent somatotroph proliferation, and autonomous GH release independent of GHRH.
#### The GH / IGF-1 Axis
- GH is secreted in a pulsatile manner by anterior pituitary somatotropes.
- GH stimulates the synthesis and secretion of **Insulin-like Growth Factor 1 (IGF-1)** (formerly called _Somatomedin C_), primarily in the liver, as well as locally in peripheral target tissues (cartilage, bone, muscle).
- Circulating IGF-1 is bound to **IGF-Binding Protein 3(IGFBP-3)** and an acid-labile subunit ($\text{ALS}$).
- While GH exerts direct lipolytic and anti-insulin metabolic actions, most somatic and chondrogenic growth-promoting actions are mediated indirectly via **IGF-1**.
- In cases of acromegaly extra-pituitary secretion of GH causes the classic acromegaly symptoms.
#### Metabolic Derangements
1. **Carbohydrate Metabolism (Diabetogenic Action)**:
    - GH acts as an insulin antagonist: it increases hepatic gluconeogenesis, enhances glycogenolysis, and impairs peripheral glucose uptake in skeletal muscle and adipose tissue.
    - This induces a state of hyperinsulinemia, compensatory insulin resistance, glucose intolerance, and frank **Type 2 Diabetes Mellitus** in 10% to 25% of acromegalic patients.
2. **Lipid Metabolism**:
    - GH stimulates lipolysis in adipose tissue, releasing free fatty acids ($\text{FFAs}$) into circulation, providing energy while exacerbating tissue insulin resistance.
3. **Protein & Mineral Metabolism**:
    - GH increases cellular amino acid uptake and protein synthesis, creating a positive nitrogen and phosphorus balance.
    - Promotes renal tubular retention of $\text{Na}^+$, $\text{K}^+$, and water (mediating extracellular fluid volume expansion and hypertension).
    - Enhances intestinal calcium absorption and bone turnover, leading to hypercalciuria and an increased risk of renal calculi.

---
### Clinical Features
The manifestations of Acromegaly are widespread, affecting the skeletal system, visceral organs, and metabolism. 

> [!warning] Diagram Alert
> illustration demonstrating the characteristic facial and acral features of a patient with acromegaly including prognathism frontal bossing and enlarged hands
![acromegaly](https://my.clevelandclinic.org/-/scassets/images/org/health/articles/17743-acromegaly)
##### 1. Skeletal and Cutaneous Manifestations
* **Acromegalic Facies**: Overgrowth of the frontal, malar, and facial bones.
* **Prognathism**: Noticeable protrusion of the lower jaw.
* **Frontal Bossing**: Prominence of supraorbital ridges and malar bones.
* **Acral Enlargement**: Thickening and enlargement of the extremities, notably the hands and feet. 
* **Increased Heel Pad Thickness**: Due to soft tissue hypertrophy.
* **Skeletal Changes**: Broad, barrel-shaped chest, thickening of flat bones (clavicles, ribs, sternum), and vertebral overgrowth leading to dorsal **kyphosis**.
* **[[Hirsutism]]**: Excess body hair growth.
* **[[Osteoarthritis]]**: Hypertrophy of articular cartilage and bone ends leads to osteoarthritic changes, joint enlargement, crepitus, and severe degenerative back and joint pain.
* **Dental Changes**: Widening of spaces between lower incisor teeth.
* **Ororhinolaryngeal**: Enlargement of the nose, lips, and tongue (**macroglossia**); hypertrophy of laryngeal soft tissues and vocal cords leading to a deep, hollow, or hoarse voice.
##### 2. Visceral Manifestations
* **Visceromegaly**: Splanchnic organ enlargement affecting the heart, liver, kidneys, and spleen.
* **[[Macroglossia]]**: Enlargement of the tongue, which can contribute to sleep apnea and speech difficulties.
##### 3. Endocrine and Metabolic Manifestations
- **Glucose Intolerance**: Growth Hormone acts as a potent diabetogenic and anti-insulin agent, inducing [[Diabetes Mellitus|hyperglycemia]] and resulting in Insulin resistance.
- **[[Gynecomastia]] and Lactation**: Often seen due to the co-secretion of Prolactin from a mixed Pituitary tumor.
- **Glucose Intolerance / Type 2 Diabetes**: Due to anti-insulin state.
- **Hyperprolactinemia**: Occurs in 20% to 40% due to tumor co-secretion of prolactin or pituitary stalk compression ("stalk effect"), presenting with galactorrhea, amenorrhea, decreased libido, or erectile dysfunction.
- **Colonic Neoplasia**: Increased incidence of non-malignant adenomatous colonic polyps and **colonic adenocarcinoma** (2- to 3-fold increased mortality); mandates baseline colonoscopy at diagnosis.
##### 4. Neurological Manifestations
* **Bitemporal Hemianopia**: A classic visual field defect caused by the upward expansion of a Pituitary macroadenoma compressing the optic chiasm.
##### 5. Dermatological Manifestations
- **Hyperhidrosis & Seborrhea**: Excessive sweating with body odor and oily skin due to sweat and sebaceous gland hypertrophy (a major clinical marker of disease activity).
- **Skin Tags (Acrochordons)**: Multiple fibroepithelial polyps, often associated with insulin resistance and colonic polyps.
- **Skin Changes**: Thickened, coarse, doughy skin; acanthosis nigricans; cutis verticis gyrata^[![cutis verticis gyrata|250](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d8/Shuttleworth_Potts_Plate_I_(2).jpg/250px-Shuttleworth_Potts_Plate_I_(2).jpg)].

>Mnemonic for Acromegaly Features: "ACROMEGALY"
> A - Arthropathy & Acral enlargement (spade-like hands, thick heel pads)
> C - Cardiomyopathy & Cardiovascular disease (LVH, HTN)
> R - Ring size & shoe size increase
> O - Organomegaly (macroglossia, goiter, hepatomegaly)
> M - Metabolic changes (Insulin resistance, Diabetes)
> E - Excess sweating (Hyperhidrosis) & Oily skin
> G - Gap teeth (Widened interdental spacing, prognathism)
> A - Apnea (Obstructive Sleep Apnea)
> L - Local mass effects (Bitemporal hemianopia, headache)
> Y - Yelling/Hoarse deep voice

##### 6. Cardiovascular System (Primary Cause of Mortality)
- **Hypertension**: Present in 30% to 50% of patients due to sodium/water retention and vascular hypertrophy.
- **Acromegalic Cardiomyopathy**: Biventricular concentric hypertrophy, left ventricular hypertrophy (LVH), diastolic dysfunction, symmetrical interstitial fibrosis, and arrhythmias.
- Accelerated atherosclerosis and premature coronary artery disease.
##### 7. Respiratory & Neurological Manifestations
- **Obstructive Sleep Apnea Syndrome (OSAS)**: Occurs in $>60\%$ of patients due to macroglossia, pharyngeal soft tissue hypertrophy, and craniofacial skeletal changes.
- **Headaches**: Persistent severe frontal or temporal headaches caused by dural stretch or local mass effect from the pituitary adenoma.
- **Visual Field Defects**: Bitemporal hemianopia caused by upward suprasellar extension compressing the optic chiasm.
- **Carpal Tunnel Syndrome**: Compression of the median nerve at the flexor retinaculum of the wrist due to synovial palmar edema and soft tissue overgrowth.
- **Proximal Myopathy**: Muscle weakness with type 1 muscle fiber hypertrophy and type 2 atrophy.
---
#### Clinical Summary Table

| Clinical Sign / Symptom | Underlying Pathophysiology |
| :--- | :--- |
| **Bitemporal hemianopia** | Mechanical compression of the optic chiasm by an expanding Anterior Pituitary tumor. |
| **Prognathism & Acral Enlargement** | Growth Hormone-driven proliferation of bone and soft tissues in acral parts (hands, feet, jaw). |
| **Glucose intolerance** | Diabetogenic effect of Growth Hormone impairing peripheral glucose uptake. |
| **Lactation & Gynecomastia** | Co-secretion of Prolactin by proliferating Lactotrophs in the tumor. |

---
### Diagnostic Approach

```mermaid
graph TD
    %% Node Definitions
    Start[Clinical Suspicion of Acromegaly<br><i>Coarse facies, spade-like hands, HTN, OSAS, Diabetes</i>]
    IGF1[Measure Serum IGF-1]
    
    NormalIGF1[Normal for Age/Sex]
    ElevatedIGF1[Elevated for Age/Sex]
    
    OGTT[Perform 75 g Oral Glucose Tolerance Test]
    
    NormalOGTT[Nadir GH < 0.4 µg/L<br><i>Normal Suppression</i>]
    AbnormalOGTT[Nadir GH ≥ 0.4 µg/L<br><i>Confirmed Acromegaly</i>]
    
    MRI[Contrast-Enhanced Pituitary MRI Scan]
    
    Tumor[Pituitary Tumor<br><i>e.g., Macroadenoma</i>]
    NormalMRI[Normal / Hyperplasia]
    
    Ectopic[Workup Ectopic GHRH / GH<br><i>Chest/Abdominal CT/PET</i>]
    
    Excluded1([<b>Acromegaly Excluded</b>])
    Excluded2([<b>Acromegaly Excluded</b>])
    Management([<b>Neurosurgical / Medical Management</b>])

    %% Flow Connections
    Start --> IGF1
    
    IGF1 -->|Normal| NormalIGF1
    IGF1 -->|Elevated| ElevatedIGF1
    
    NormalIGF1 --> Excluded1
    ElevatedIGF1 --> OGTT
    
    OGTT -->|Suppressed| NormalOGTT
    OGTT -->|No Suppression| AbnormalOGTT
    
    NormalOGTT --> Excluded2
    AbnormalOGTT --> MRI
    
    MRI -->|Positive| Tumor
    MRI -->|Negative/Inconclusive| NormalMRI
    
    Tumor --> Management
    NormalMRI --> Ectopic

    %% Style Classes & Styling
    classDef normal stroke:#2ca02c,stroke-width:2px,fill:#e2f0d9;
    classDef abnormal stroke:#d62728,stroke-width:2px,fill:#fce4d6;
    classDef neutral stroke:#333,stroke-width:2px,fill:#fff;
    classDef final stroke:#1f77b4,stroke-width:3px,fill:#deebf7;

    class Start,IGF1,OGTT,MRI neutral;
    class NormalIGF1,NormalOGTT normal;
    class ElevatedIGF1,AbnormalOGTT,Tumor,NormalMRI,Ectopic abnormal;
    class Excluded1,Excluded2,Management final;
```
#### Step 1: Initial Screening
- **Serum IGF-1 (Insulin-like Growth Factor 1)**: The single ==best== initial screening test. #pgmedicine
    - Unlike GH, IGF-1 levels are stable throughout the day without pulsatile fluctuations, reflecting integrated 24-hour GH secretion.
    - _Result_: Elevated age and sex matched IGF-1 strongly points to acromegaly.
    - _Note_: Single random GH measurement is **not** diagnostic due to pulsatile secretion and short half-life.
#### Step 2: Confirmatory Testing
- **75 g Oral Glucose Tolerance Test (OGTT) with Serum GH Measurement**: The gold standard diagnostic confirmation test.
    - _Procedure_: Administer 75 g oral glucose after an overnight fast; measure serum GH at baseline and every 30 minutes for 2 hours.
    - _Normal Response_^[This surge acts as a powerful feedback signal to the brain, stimulating the hypothalamus to release **somatostatin** (the growth hormone-inhibiting hormone). Somatostatin signals the pituitary gland to **temporarily shut down** the secretion of Growth Hormone.]: Hyperglycemia suppresses serum GH to $<0.4\ \mu\text{g/L}$ (or $<0.5\ \mu\text{g/L}$ on older assays).
    - _Diagnostic of Acromegaly_: Failure of serum GH to suppress to $<0.4\ \mu\text{g/L}$, or a **paradoxical rise** in GH following glucose administration.
#### Step 3: Anatomical Localization & Imaging
- **Gadolinium-Enhanced Pituitary MRI**: The imaging modality of choice.
    - Identifies pituitary macroadenoma^[![pituitary macroadenoma|186](https://i.pinimg.com/1200x/96/71/6e/96716e9e75655e62929e1ffa2e14c05f.jpg)] ($>10\text{ mm}$) or microadenoma ($<10\text{ mm}$) in $>75\% - 90\%$ of patients.
    - Demonstrates tumor size, suprasellar extension with optic chiasm compression, and cavernous sinus invasion.
- **Ectopic Workup** (if MRI is negative or reveals diffuse pituitary hyperplasia without adenoma):
    - Measure plasma **GHRH** levels.
    - Perform CECT chest/abdomen or somatostatin receptor scintigraphy / $^{68}\text{Ga}$-DOTATATE PET-CT to locate bronchial carcinoid, pancreatic NET(neuroendocrine tumor), or SCLC(Small cell lung cancer).
#### Step 4: Baseline Comorbidity & Pituitary Axis Evaluation
- **Anterior Pituitary Hormones**: Evaluate for hypopituitarism (baseline cortisol, TSH, free $T_4$, LH, FSH, testosterone/estradiol).
- **Serum Prolactin**: Checked in all patients to assess co-secretion or stalk compression.
- **Visual Field Testing**: Formal perimetry (Goldmann or automated) if MRI shows optic chiasm compression.
- **Cardiovascular & Metabolic**: Echocardiogram (evaluating LVH and cardiomyopathy), ECG, fasting plasma glucose/HbA1c, lipid profile.
- **Screening Colonoscopy**: Mandatory at diagnosis to screen for adenomatous polyps and colonic cancer.
- **Polysomnography**: To evaluate Obstructive Sleep Apnea.

| Diagnostic Parameter             | Normal Individual                                | Acromegaly Patient                                               |
| :------------------------------- | :----------------------------------------------- | :--------------------------------------------------------------- |
| **Random GH**                    | Fluctuate pulsatiles ($0.1 - 10\ \mu\text{g/L}$) | Markedly elevated, elevated basal baseline                       |
| **Serum IGF-1**                  | Normal for age and sex                           | Elevated ($>2\text{ SD}$ above normal)                           |
| **OGTT Nadir GH (75 g glucose)** | Suppresses to $<0.4\ \mu\text{g/L}$              | Fails to suppress ($\ge 0.4\ \mu\text{g/L}$) or paradoxical rise |
| **Pituitary MRI**                | Normal pituitary tissue                          | Macroadenoma ($>10\text{ mm}$) or Microadenoma                   |

---
### Treatment and Management

```mermaid
graph TD
    %% Main Node
    MS[Management Strategy for Acromegaly]

    %% First Level Nodes
    Surgical[Surgical <br><i>First-Line for Most</i>]
    Medical[Medical Therapy <br><i>Adjunctive / Unresectable / Surgical Failure</i>]
    Radiation[Radiation Therapy <br><i>Third-Line</i>]

    %% Connect Main to First Level
    MS --> Surgical
    MS --> Medical
    MS --> Radiation

    %% Surgical Subtree
    Surgical --> TSR[Transsphenoidal Resection <br>Endoscopic / Microscopic]

    %% Medical Subtree
    Medical --> SSA[Somatostatin Receptor Ligands SSAs]
    Medical --> GHRA[GH Receptor Antagonist]
    Medical --> DA[Dopamine Agonists]

    %% Medical Details
    SSA --> SSA_D[Octreotide LAR, Lanreotide, Pasireotide]
    GHRA --> GHRA_D[Pegvisomant <br><i>For SSA-resistant cases</i>]
    DA --> DA_D[Cabergoline <br><i>Mild disease / co-secreting PRL</i>]

    %% Radiation Subtree
    Radiation --> SRS[Stereotactic Radiosurgery <br>Gamma Knife]
    Radiation --> CRT[Conventional Fractionated Radiotherapy]

    %% Styling
    style MS fill:#1A365D,stroke:#333,stroke-width:2px,color:#FFF
    style Surgical fill:#2A4365,stroke:#333,stroke-width:1px,color:#FFF
    style Medical fill:#2C5282,stroke:#333,stroke-width:1px,color:#FFF
    style Radiation fill:#2B6CB0,stroke:#333,stroke-width:1px,color:#FFF
```
#### Goals of Therapy
1. Bio-normalization of hormone hypersecretion: OGTT nadir $\text{GH} <0.4\ \mu\text{g/L}$ (or random $\text{GH} <1.0\ \mu\text{g/L}$) and normalization of age-/sex-matched **serum IGF-1**.
2. Surgical tumor ablation or mass reduction.
3. Relief of optic nerve / central mass pressure effects.
4. Reversal of systemic comorbidities and normalization of mortality rates to match the general population.
#### A. Surgical Management (First-Line Treatment)
- **Transsphenoidal Surgery (TSS)** (Endoscopic or Microscopic): Treatment of choice for almost all microadenomas and re-sectable macroadenomas.
- _Outcomes_:
    - **Microadenomas**: Cure rates $>70\%$ to $80\%$.
    - **Macroadenomas**: Cure rates $<50\%$; surgical debulking reduces tumor mass and enhances responsiveness to subsequent medical therapy.
- _Postoperative Monitoring_: Measure serum GH within hours and serum IGF-1 at 6–12 weeks post-op; re-evaluate pituitary axis and repeat MRI at 3–4 months.
#### B. Pharmacotherapy
Pharmacotherapy is indicated when surgery fails to achieve biochemical cure, as primary therapy in surgical non-candidates or unresectable tumors, or preoperatively to debulk huge tumors.
##### 1. Somatostatin Receptor Ligands (SSAs / Somatostatin Analogues)
- **Drugs**: **Octreotide LAR**, **Lanreotide Autogel**, **Pasireotide LAR**.
- **Mechanism of Action**: Synthetic peptide analogues of somatostatin that bind preferentially to somatostatin receptor sub-types 2 and 5 ($SST_2, SST_5$) on pituitary somatotropes. Inhibit GH synthesis and exocytosis, normalize IGF-1 in $\approx 50\%$ of patients, and induce moderate tumor shrinkage.
- **Dosing & Administration**:
    - _Octreotide LAR_: 10 mg to 30 mg IM once every 4 weeks.
    - _Lanreotide Autogel_: 60 mg to 120 mg deep SC once every 4 weeks.
    - _Oral Octreotide_: 40 mg to 80 mg daily oral capsules for biochemical maintenance.
    - _Pasireotide LAR_: Multi-receptor ligand ($SST_1, SST_2, SST_3, SST_5$); effective in octreotide/lanreotide-resistant cases.
- **Adverse Effects**: Abdominal cramps, diarrhea, nausea, steatorrhea. Biliary sludge and **cholelithiasis** (gallstones) in 25% to 33% due to inhibition of gallbladder contractility. Hyperglycemia / impaired glucose tolerance (especially pasireotide). Asymptomatic sinus bradycardia.
##### 2. Growth Hormone Receptor Antagonist
- **Drug**: **Pegvisomant**.
- **Mechanism of Action**: Genetically engineered recombinant mutant GH analogue that selectively binds to peripheral GH receptors and prevents functional receptor dimerization and intracellular JAK-STAT signaling.
- **Efficacy**: Highly effective at normalizing serum **IGF-1** in $>90\%$ of patients resistant to SSAs.
- **Key Pitfall**: **Does NOT lower GH levels or shrink pituitary tumor size** (in fact, circulating GH levels rise due to loss of negative feedback).
- **Dosing**: 10 mg to 30 mg SC daily self-injection.
- **Adverse Effects**: Asymptomatic elevation of liver transaminases (requires serial LFT monitoring), lipohypertrophy at SC injection sites.
##### 3. Dopamine Receptor Agonists
- **Drugs**: **Cabergoline**, **Bromocriptine**.
- **Mechanism of Action**: Dopamine agonists stimulate GH in healthy individuals but **paradoxically suppress GH release** in patients with acromegaly.
- **Indications**: Mild residual acromegaly, or when acromegaly is co-associated with hyperprolactinemia.
- **Dosing**: Cabergoline 0.5 mg/day up to 1 mg to 2 mg/week (higher than prolactinoma dosing).
- **Adverse Effects**: Nausea, postural hypotension, dizziness, nasal congestion.

| Drug Class                        | Examples                   | Primary Mechanism                                        | Effect on GH                     | Effect on IGF-1                | Effect on Tumor Size               | Key Adverse Effects                                      |
| :-------------------------------- | :------------------------- | :------------------------------------------------------- | :------------------------------- | :----------------------------- | :--------------------------------- | :------------------------------------------------------- |
| **Somatostatin Analogues (SSAs)** | Octreotide LAR, Lanreotide | Agonist at $SST_2, SST_5$ receptors on somatotropes      | Decreased                        | Decreased (Normalized in ~50%) | Tumor Shrinkage (~30-50%)          | Abdominal pain, steatorrhea, gallstones (cholelithiasis) |
| **GH Receptor Antagonist**        | Pegvisomant                | Blocks peripheral GH receptor dimerization               | **Increased** (Loss of feedback) | Decreased (Normalized in >90%) | **None** (Requires MRI monitoring) | Transaminitis (hepatotoxicity), lipohypertrophy          |
| **Dopamine Agonists**             | Cabergoline, Bromocriptine | $D_2$ agonist $\rightarrow$ paradoxical inhibition of GH | Decreased (Mild effect)          | Decreased (Mild effect)        | Minimal to mild shrinkage          | Nausea, postural hypotension, dizziness                  |

#### C. Radiotherapy (Third-Line Treatment)
- **Indications**: Adjuvant therapy for persistent acromegaly post-surgery where medical therapy is ineffective, contraindicated, or unaffordable.
- **Modalities**:
    - _Stereotactic Radiosurgery (Gamma Knife)_: Preferred; targeted high-dose radiation in a single session with less radiation to surrounding structures.
    - _Conventional Fractionated Radiotherapy_: 45 Gy to 50 Gy delivered in daily fractions over 5 to 6 weeks.
- **Disadvantages**:
    - Very slow therapeutic onset: GH and IGF-1 levels take 5 to 15 years to normalize.
    - High risk of late **panhypopituitarism** ($>50\%$ to $70\%$ at 10 years), requiring lifelong hormone replacement.
    - Potential secondary optic nerve injury, cognitive deficits, and radiation-induced secondary cranial neoplasms.

### Complications
```mermaid
graph LR
    %% Main Node
    CA[Complications of Acromegaly]

    %% First Level Categorization
    Cardio[Cardiovascular <br><i>Leading Cause of Death ~50%</i>]
    Resp[Respiratory]
    Metabolic[Metabolic & Endocrine]
    OncoMusc[Oncological & Musculoskeletal]

    %% Connect Main to Categories
    CA --> Cardio
    CA --> Resp
    CA --> Metabolic
    CA --> OncoMusc

    %% Cardiovascular Subtree
    Cardio --> C1[Biventricular Concentric LVH & Cardiomyopathy]
    Cardio --> C2[Sustained Systemic Hypertension]
    Cardio --> C3[Arrhythmias & Congestive Heart Failure]

    %% Respiratory Subtree
    Resp --> R1[Obstructive Sleep Apnea OSAS]
    Resp --> R2[Upper Airway Compromise & Laryngeal Stenosis]

    %% Metabolic Subtree
    Metabolic --> M1[Type 2 Diabetes Mellitus & Severe Insulin Resistance]
    Metabolic --> M2[Hypertriglyceridemia & Hypercalciuria]
    Metabolic --> M3[Secondary Hypopituitarism <br><i>Post-Surgical / Post-RT</i>]

    %% Oncological & Musculoskeletal Subtree
    OncoMusc --> O1[Colonic Polyps & Colonic Adenocarcinoma]
    OncoMusc --> O2[Severe Deforming Osteoarthritis & Kyphosis]
    OncoMusc --> O3[Bitemporal Hemianopia & Optic Atrophy]

    %% Styling
    style CA fill:#7B1FA2,stroke:#333,stroke-width:2px,color:#FFF
    style Cardio fill:#8E24AA,stroke:#333,stroke-width:1px,color:#FFF
    style Resp fill:#9C27B0,stroke:#333,stroke-width:1px,color:#FFF
    style Metabolic fill:#AB47BC,stroke:#333,stroke-width:1px,color:#FFF
    style OncoMusc fill:#BA68C8,stroke:#333,stroke-width:1px,color:#FFF
```
1. **Cardiovascular Complications**: Primary cause of death in acromegaly. Includes severe hypertension, left ventricular hypertrophy, dilated cardiomyopathy, cardiac failure, and premature coronary artery disease.
2. **Respiratory Complications**: Severe OSAS, upper airway tissue hypertrophy causing acute airway compromise during anesthesia or sleep.
3. **Oncological Complications**: 2- to 3-fold increased risk of **colonic adenocarcinoma** and premalignant adenomatous polyps.
4. **Musculoskeletal Complications**: Severe deforming osteoarthritis, joint destruction, spinal canal stenosis, and vertebral compression fractures.
5. **Prognosis**: Untreated acromegaly reduces life expectancy by approximately 10 years. Achieving biochemical control (normalizing IGF-1 and OGTT nadir $\text{GH} <0.4\ \mu\text{g/L}$) completely restores life expectancy to normal control levels.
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
