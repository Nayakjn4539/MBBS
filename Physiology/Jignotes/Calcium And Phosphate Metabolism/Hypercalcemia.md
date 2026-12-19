---
status: pending
tags: []
subject: Physiology
topic: Calcium And Phosphate Metabolism
up: 941
---
# Hypercalcemia
### **Overview of Calcium Distribution & Physiology**
**Total Body Calcium & Distribution:**
- Calcium is an essential divalent cation vital for neuromuscular signaling, cardiac contractility, hormone secretion, cell membrane stability, and blood coagulation.
- About **99% of total body calcium** (~1 kg) is immobilized in the skeletal matrix as crystalline **hydroxyapatite** $Ca_{10}(PO_4)_6(OH)_2$, serving both structural and metabolic reservoir functions.
- The remaining **1%** resides in extracellular fluid (ECF) and soft tissues.

**Forms of Plasma Calcium:** Normal total serum calcium ranges tightly between **9.0–11.0 mg/dL** (2.2–2.5 mmol/L or 4.5–5.5 mEq/L). Circulating calcium exists in three distinct physiological states:

1. **Free / Ionized Calcium ($\text{Ca}^{2+}$)**: Represents **~50%** (5.0 mg/dL) of total serum calcium; this is the **physiologically and metabolically active** diffusible form subject to hormonal regulation.
2. **Protein-Bound Calcium**: Represents **~40%** (4.0 mg/dL), non-diffusible, bound primarily to **albumin**.
3. **Complexed Calcium**: Represents **~10%** (1.0 mg/dL), diffusible, complexed with anions such as phosphate, bicarbonate, and citrate.

**Albumin Correction:** Because ~40% of calcium is albumin-bound, changes in serum albumin alter total measured calcium without affecting biologically active ionized calcium. When hypoalbuminemia is present, the **corrected total serum calcium** must be calculated: $$\text{Corrected Calcium (mg/dL)} = \text{Measured Total Calcium (mg/dL)} + 0.8 \times \left[4.0 - \text{Serum Albumin (g/dL)}\right]$$ _(In SI units: add 0.02 mmol/L for every 1 g/L decrease in serum albumin below 40 g/L)_.

---

### **Maintenance of Normal Calcium Homeostasis**

Calcium balance is maintained through an integrated feedback loop involving three target organs (**Gut, Kidneys, and Bone**) regulated by three primary calciotropic hormones (**Parathyroid Hormone, Active Vitamin D / Calcitriol, and Calcitonin**).

```mermaid
graph TD
    %% Initial Stimulus
    Stimulus["<b>[ Low Serum Ionized Calcium ]</b>"]
    
    %% Glandular Response
    Glands["<b>Parathyroid Glands (Chief Cells)</b>"]
    
    %% Hormone Secretion
    PTH["<b>Secretes Intact PTH</b>"]
    
    %% Target Organs
    Bone["<b>Bone</b><br>(Osteoclast Resorption)"]
    Kidney["<b>Kidney</b><br>(1&alpha;-Hydroxylase)"]
    Intestine["<b>Intestine</b><br>(Indirect via Calcitriol)"]
    
    %% Specific Mechanisms
    BoneMech["Mobilizes Ca²⁺<br>& Phosphate"]
    KidneyMech["Forms Active Calcitriol<br><b>[1,25(OH)₂D₃]</b>"]
    IntestMech["<b>TRPV6 & Calbindin</b><br>Increased Absorption"]
    
    %% Convergence & Homeostasis
    Homeo["<b>[ Normalizes Serum Calcium ]</b>"]
    
    %% Negative Feedback Loop
    Feedback["Inhibits PTH Secretion<br><b>(Negative Feedback via CaSR)</b>"]

    %% Flow Connections
    Stimulus --> Glands
    Glands --> PTH
    PTH --> Bone
    PTH --> Kidney
    PTH --> Intestine
    
    Bone --> BoneMech
    Kidney --> KidneyMech
    Intestine --> IntestMech
    
    BoneMech --> Homeo
    KidneyMech --> Homeo
    IntestMech --> Homeo
    
    Homeo --> Feedback
    Feedback -.->|<b>Shuts down loop</b>| Glands

    %% Styling & Theme Color Coding
    classDef default fill:#fcfcfc,stroke:#333,stroke-width:1.5px;
    classDef stimulus fill:#ffebee,stroke:#c62828,stroke-width:2px,font-weight:bold;
    classDef gland fill:#fff8e1,stroke:#ffb300,stroke-width:2px;
    classDef organ fill:#e1f5fe,stroke:#0288d1,stroke-width:1.5px;
    classDef homeo fill:#e8f5e9,stroke:#2e7d32,stroke-width:2.5px,font-weight:bold;
    
    class Stimulus stimulus;
    class Glands,PTH gland;
    class Bone,Kidney,Intestine,BoneMech,KidneyMech,IntestMech organ;
    class Homeo,Feedback homeo;
```

#### 1. Parathyroid Hormone (PTH)
- **Synthesis & Sensing**: Secreted by the chief cells of the four parathyroid glands as an 84-amino-acid peptide.
- **Calcium-Sensing Receptor (CaSR)**: Parathyroid chief cells and renal tubular cells express the G-protein coupled **CaSR**.
    - When serum $\text{Ca}^{2+}$ is normal or high, $\text{Ca}^{2+}$ binding to CaSR activates the $G_q/\text{PLC}/\text{IP}_3$ pathway, which **inhibits** PTH secretion and gene expression.
    - A fall in serum $\text{Ca}^{2+}$ reduces CaSR occupancy, triggering prompt **release of stored PTH**.
- **Organ Actions**:
    - **Bone**: Binds PTH1 receptors on osteoblasts, upregulating **RANKL** (Receptor Activator of Nuclear Factor $\kappa$-B Ligand) and downregulating Osteoprotegerin (OPG), thereby stimulating **osteoclast maturation and bone resorption** to release $\text{Ca}^{2+}$ and phosphate into the ECF.
    - **Kidney**: Promotes rapid **calcium reabsorption** in the distal convoluted tubule (DCT) and thick ascending limb (TAL); **inhibits phosphate reabsorption** in the proximal convoluted tubule (PCT) by downregulating Na/Pi co-transporters (causing phosphaturia); and **stimulates renal $1\alpha$-hydroxylase**.
    - **Intestine**: Indirectly increases intestinal calcium absorption by stimulating calcitriol synthesis.
#### 2. Calcitriol ($1,25\text{-Dihydroxyvitamin D}_3$)
- **Synthesis**: Synthesized from 7-dehydrocholesterol in the skin under UV-B light (or acquired from dietary sources) $\rightarrow$ 25-hydroxylation in the liver to $25(\text{OH})\text{D}_3$ $\rightarrow$ **$1\alpha$-hydroxylation in renal proximal tubules** (rate-limiting step stimulated by PTH, hypocalcemia, and hypophosphatemia) to active $1,25(\text{OH})_2\text{D}_3$ (Calcitriol).
- **Organ Actions**:
    - **Intestine**: Enters enterocytes and binds the intracellular Vitamin D Receptor (VDR) to induce synthesis of **Calbindin** and apical epithelial calcium channels (**TRPV6**), markedly increasing active transcellular calcium and phosphate absorption.
    - **Kidney**: Enhances renal tubular reabsorption of both calcium and phosphate.
    - **Bone**: Promotes osteoblast differentiation, alkaline phosphatase activity, and bone mineralization; synergizes with PTH in bone remodeling.
#### 3. Calcitonin
- Secreted by the parafollicular **C-cells** of the thyroid gland in response to elevated serum calcium.
- Acts as a direct antagonist to PTH by **inhibiting osteoclastic bone resorption** and increasing renal excretion of calcium and phosphate.
- Serves a minor physiological role in normal adult human calcium balance, but functions as a critical clinical tumor marker for Medullary Thyroid Carcinoma (MTC) and a pharmacological antiresorptive agent.

---

### Etiology & Pathophysiology of Hypercalcemia
Hypercalcemia is defined as a total serum calcium $>11.0\text{ mg/dL}$ ($>2.75\text{ mmol/L}$) or ionized calcium $>5.3\text{ mg/dL}$. Etiologies are broadly divided into **PTH-dependent** (elevated or inappropriately normal PTH) and **PTH-independent** (suppressed PTH) conditions.

#### 1. PTH-Dependent Hypercalcemia (Elevated / Normal Intact PTH)
- **Primary Hyperparathyroidism (PHPT)**:
    - Most common cause of hypercalcemia in outpatients.
    - Caused by a solitary parathyroid adenoma (~80–85%), chief cell hyperplasia (~10–15%), multiple adenomas (~2%), or parathyroid carcinoma ($<1\%$).
    - May occur sporadically or as part of **Multiple Endocrine Neoplasia**:
        - **MEN 1 (Wermer Syndrome)**: Parathyroid hyperplasia/adenomas + Pancreatic neuroendocrine tumors (e.g., Gastrinoma, Insulinoma) + Pituitary adenomas.
        - **MEN 2A (Sipple Syndrome)**: Parathyroid hyperplasia + Medullary Thyroid Carcinoma + Pheochromocytoma.
        - **Hyperparathyroidism-Jaw Tumor (HPT-JT) Syndrome**: Parathyroid adenomas/carcinomas + Fibro-osseous jaw tumors (_CDC73/HRPT2_ mutation).
- **Tertiary Hyperparathyroidism**:
    - Develops after long-standing secondary hyperparathyroidism (e.g., in end-stage renal disease), leading to autonomous, unsuppressible parathyroid nodular hyperplasia and hypercalcemia.
- **Familial Hypocalciuric Hypercalcemia (FHH)**:
    - Autosomal dominant **inactivating loss-of-function mutation** in the _CASR_ gene (or _GNA11_ / _AP2S1_).
    - Impairs calcium sensing in parathyroid glands (shifting the set-point for PTH suppression to higher calcium levels) and in renal TAL tubules (enhancing tubular calcium reabsorption).
    - Manifests as lifelong mild asymptomatic hypercalcemia with **low urinary calcium clearance** ($\text{Urine Ca/Cr clearance ratio} < 0.01$).
- **Lithium Therapy**:
    - Lithium shifts the CaSR set-point, decreasing receptor sensitivity and mimicking FHH or causing parathyroid hyperplasia with elevated PTH.

#### **2. PTH-Independent Hypercalcemia (Suppressed Intact PTH)**
- **Malignancy-Associated Hypercalcemia (HCM)**:
    - Most common cause in hospitalized patients.
    - **Humoral Hypercalcemia of Malignancy (HHM) (~80%)**: Ectopic secretion of **Parathyroid Hormone-Related Peptide (PTHrP)** by solid tumors (squamous cell carcinomas of lung, head and neck, esophagus, cervix; renal cell, urothelial, or ovarian cancer). PTHrP binds PTH1 receptors in bone and kidney, mimicking PTH actions.
    - **Local Osteolytic Hypercalcemia (~20%)**: Direct bone marrow destruction or osteolytic metastases from solid tumors (breast cancer) or hematologic malignancies (multiple myeloma, lymphoma), mediated by local osteoclast-activating cytokines (IL-1, TNF, RANKL) and Prostaglandin $E_2$ ($PGE_2$).
    - **Lymphoma-Mediated**: Ectopic expression of $1\alpha$-hydroxylase by lymphoma cells or adjacent tumor-associated macrophages, producing excessive $1,25(\text{OH})_2\text{D}$.
- **Granulomatous Diseases**:
    - Sarcoidosis, tuberculosis, berylliosis, histoplasmosis, and coccidioidomycosis.
    - Extrarenal synthesis of $1,25(\text{OH})_2\text{D}$ by activated granuloma macrophages independently of PTH control.
- **Vitamin D & Vitamin A Intoxication**:
    - Ingestion of massive doses of Vitamin D (or active metabolites) or Vitamin A ($>50,000\text{ IU/day}$), stimulating osteoclast activity and GI calcium absorption.
- **High Bone Turnover States**:
    - Severe thyrotoxicosis (T3/T4 directly stimulate bone resorption).
    - Prolonged immobilization (especially in growing adolescents or patients with Paget's disease of bone).
- **Medications & Miscellaneous**:
    - **Thiazide Diuretics**: Increase distal renal tubular calcium reabsorption and induce volume contraction, unmasking underlying mild hyperparathyroidism or high bone turnover.
    - **Milk-Alkali Syndrome**: Excessive ingestion of calcium carbonate supplements together with absorbable alkali (antacids), causing the triad of hypercalcemia, metabolic alkalosis, and renal failure.
    - **Endocrine**: Acute adrenal insufficiency (hemoconcentration and reduced renal clearance), VIPoma, Acromegaly.
    - **Williams Syndrome**: Idiopathic infantile hypercalcemia with supravalvular aortic stenosis, elfin facies, and heightened sensitivity to vitamin D.

---

### **Clinical Features & System-Wise Manifestations**
Mnemonic: **"Bones, Stones, Abdominal Groans, and Psychiatric Overtones"**. Mild hypercalcemia ($<11.5\text{ mg/dL}$) is often asymptomatic; severe or acute hypercalcemia ($>13–14\text{ mg/dL}$) causes systemic decompensation.

```mermaid
graph TD
    %% Main Entry
    Root["<b>Hypercalcemia Systemic Effects</b>"]

    %% Core System Branches
    Renal["<b>Renal</b>"]
    GI["<b>Gastrointestinal</b>"]
    Neuro["<b>Neuromuscular</b>"]

    Root --> Renal
    Root --> GI
    Root --> Neuro

    %% Renal Details
    Renal --> R1["• Polyuria & Polydipsia<br>• Nephrolithiasis<br>• Nephrocalcinosis<br>• Renal Failure <i>(AKI)</i>"]

    %% GI Details
    GI --> G1["• Anorexia, Nausea, Vomiting<br>• Severe Constipation<br>• Peptic Ulcers <i>(via Gastrin stimulation)</i><br>• Acute Pancreatitis"]

    %% Neuro Details
    Neuro --> N1["• Muscle Weakness & Hyporeflexia<br>• Lethargy, Confusion, Psychosis<br>• <b>Stupor & Coma</b> <i>(Typically >14 mg/dL)</i>"]

    %% Convergence into Cardiovascular
    R1 --> Cardio["<b>Cardiovascular / ECG</b><br>• Hypertension<br>• Shortened QT Interval<br>• Bradycardia & Arrhythmias"]
    G1 --> Cardio
    N1 --> Cardio

    %% Styling & Theme Color Coding
    classDef default fill:#fcfcfc,stroke:#333,stroke-width:1.5px;
    classDef main fill:#ffebee,stroke:#c62828,stroke-width:2.5px,font-weight:bold;
    classDef system fill:#fff8e1,stroke:#ffb300,stroke-width:2px;
    classDef detail fill:#ffffff,stroke:#cfd8dc,stroke-width:1px;
    classDef cvs fill:#e1f5fe,stroke:#0288d1,stroke-width:2px,font-weight:bold;
    
    class Root main;
    class Renal,GI,Neuro system;
    class R1,G1,N1 detail;
    class Cardio cvs;
```

#### 1. Renal System
- **Polyuria & Polydipsia**: Hypercalcemia antagonizes Antidiuretic Hormone (ADH/Vasopressin) actions at the renal collecting duct (inducing nephrogenic diabetes insipidus) and impairs urinary concentrating ability.
- **Nephrolithiasis**: Recurrent calcium oxalate or calcium phosphate renal calculi.
- **Nephrocalcinosis & Renal Failure**: Metastatic calcium deposition in renal tubular basement membranes and parenchyma leads to tubulointerstitial nephritis, impaired GFR, and acute or chronic renal failure.
#### 2. Gastrointestinal System
- **Anorexia, Nausea, Vomiting, & Severe Constipation**: Caused by decreased smooth muscle tone and contractility in the gastrointestinal tract wall.
- **Peptic Ulcer Disease**: Direct stimulation of gastric G-cells by hypercalcemia induces excess **gastrin** release.
- **Acute Pancreatitis**: Calcium deposition in pancreatic ducts and localized autoactivation of trypsinogen lead to inflammation.
#### 3. Neuromuscular & Central Nervous System
- **Neuromuscular**: Proximal muscle weakness, myopathy, fatigue, and sluggish deep tendon reflexes (hyporeflexia).
- **Central Nervous System**: Impaired concentration, apathy, mood swings, depression, memory loss, confusion, disorientation, hallucinations, psychosis ("psychic moans"), stupor, and progressive **coma** at high levels ($>14–15\text{ mg/dL}$).
#### 4. Cardiovascular System & ECG Changes
- **Hypertension**: Direct vasoconstriction and increased vascular tone.
- **ECG Changes**:
    - **Shortened QT Interval (Pathognomonic)**: Accelerated ventricular repolarization.
    - Prolonged PR interval, QRS complex widening, T-wave flattening or inversion.
    - Severe hypercalcemia predisposes to bradycardia, AV block, ventricular arrhythmias, and cardiac arrest in systole ("calcium rigor") at levels $>15–17\text{ mg/dL}$.

```
  Normal ECG:         P-wave ─── QRS ────── T-wave (Normal QT: ~0.40s)
                                  └─── QT ───┘

  Hypercalcemia ECG:  P-wave ─── QRS ── T-wave   (Shortened QT: ~0.26–0.35s)
                                  └── QT ──┘
```

```mermaid
graph LR
    subgraph Normal ["Normal ECG Reference Profile (QT ~0.40s)"]
        direction LR
        P1["P-wave"] --- Line1["───"] --> QRS1["QRS Complex"]
        QRS1 --- Line2["──────"] --> T1["T-wave"]
        
        %% Visual Bracket for Normal QT
        QRS1 -.->|<b>Normal QT Interval</b>| T1
    end

    subgraph Hyper ["Hypercalcemia ECG Profile (Shortened QT ~0.26–0.35s)"]
        direction LR
        P2["P-wave"] --- Line3["───"] --> QRS2["QRS Complex"]
        QRS2 --- Line4["──"] --> T2["T-wave"]
        
        %% Visual Bracket for Shortened QT
        QRS2 -.->|<b>Shortened QT Interval</b>| T2
    end

    %% Visual Comparison link
    Normal ===>|<b>Calcium accelerates phase 2 plateau</b>| Hyper

    %% Styling & Color Coding
    classDef default fill:#fcfcfc,stroke:#333,stroke-width:1.5px;
    classDef normStyle fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px;
    classDef hyperStyle fill:#ffebee,stroke:#c62828,stroke-width:2px;
    classDef wave fill:#ffffff,stroke:#546e7a,stroke-width:1.5px;
    
    class Normal normStyle;
    class Hyper hyperStyle;
    class P1,QRS1,T1,P2,QRS2,T2 wave;
```
#### 5. Musculoskeletal & Skeletal System
- Generalized bone pain, arthralgia, osteopenia, osteoporosis, and pathological fractures.
- **Osteitis Fibrosa Cystica (von Recklinghausen's Disease of Bone)**:
    - Pathognomonic skeletal destruction in severe primary hyperparathyroidism.
    - Marked osteoclastic hyperactivity causes **subperiosteal bone resorption** (specifically along the radial side of the 2nd and 3rd middle phalanges, distal clavicle, and skull "pepper-pot" appearance), loss of tooth **lamina dura**, marrow space fibrosis, and localized microhemorrhages/giant-cell fluid-filled cyst-like expansions known as **Brown Tumors**.
#### 6. Ocular & Soft Tissue
- **Band Keratopathy**: Deposition of calcium phosphate crystals across the central cornea in the subepithelial and anterior Bowman's layer.
- **Metastatic Calcification**: Ectopic calcium phosphate precipitation in blood vessels, heart valves, skin, stomach, and lungs when the serum $Ca \times P$ product is elevated.

---

### Diagnostic Approach & Workup

```mermaid
graph TD
    %% Initial Presentation
    Start["<b>Confirmed True Hypercalcemia</b><br>(Albumin-Corrected Calcium High)"]
    
    %% First Line Testing
    Start --> MeasurePTH["<b>Measure Intact PTH (iPTH)</b>"]
    
    %% Major Path Split
    MeasurePTH --> PTHDep["<b>iPTH Elevated / Normal</b><br>(PTH-Dependent Hypercalcemia)"]
    MeasurePTH --> PTHIndep["<b>iPTH Suppressed (&lt;10-15 pg/mL)</b><br>(PTH-Independent Hypercalcemia)"]
    
    %% PTH-Dependent Branch
    PTHDep --> UrineCa["<b>24-hr Urine Ca & Ca/Cr Ratio</b>"]
    UrineCa -->|<b>Ratio &lt; 0.01</b>| FHH["<b>FHH</b><br>(Familial Hypocalciuric<br>Hypercalcemia)"]
    UrineCa -->|<b>Ratio &gt; 0.02</b>| PHPT["<b>Primary HPT</b><br><i>(Order Neck Sestamibi /<br>4D-CT / USG)</i>"]
    
    %% PTH-Independent Branch
    PTHIndep --> MeasureMets["<b>Measure PTHrP & Vitamin D Metabolites</b>"]
    
    MeasureMets --> PTHrP["<b>PTHrP High</b>"]
    MeasureMets --> Vit25["<b>25(OH)D High</b>"]
    MeasureMets --> Vit125["<b>1,25(OH)₂D High</b>"]
    MeasureMets --> NormalMets["<b>Normal Metabolites</b>"]
    
    %% PTH-Independent Outcomes
    PTHrP --> HHM["<b>HHM</b><br>(Humoral Hypercalcemia of Malignancy / Solid Tumors)"]
    Vit25 --> VitDTox["<b>Vitamin D Toxicity</b>"]
    Vit125 --> Granuloma["<b>Sarcoidosis / Lymphoma</b>"]
    NormalMets --> OtherWorkup["<b>Check SPEP/UPEP,</b><br>Chest CT, Bone Scan<br><i>(Rule out Myeloma / Mets)</i>"]

    %% Styling & Theme Color Coding
    classDef default fill:#fcfcfc,stroke:#333,stroke-width:1.5px;
    classDef entry fill:#e1f5fe,stroke:#0288d1,stroke-width:2px,font-weight:bold;
    classDef process fill:#fff8e1,stroke:#ffb300,stroke-width:1.5px;
    classDef dependent fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px;
    classDef independent fill:#ffebee,stroke:#c62828,stroke-width:2px;
    
    class Start entry;
    class MeasurePTH,UrineCa,MeasureMets process;
    class PTHDep,FHH,PHPT dependent;
    class PTHIndep,PTHrP,Vit25,Vit125,NormalMets,HHM,VitDTox,Granuloma,OtherWorkup independent;
```

1. **Step 1: Confirm True Hypercalcemia**:
    - Recheck total calcium and albumin; compute **Albumin-Corrected Calcium**. Direct measurement of **ionized calcium** can be obtained if albumin levels are markedly abnormal or unstable.
2. **Step 2: Measure Intact Parathyroid Hormone (iPTH)**:
    - **iPTH Elevated or Inappropriately Normal**: Indicates PTH-mediated disease (PHPT, FHH, Tertiary HPT, or Lithium).
        - _Next step_: Order **24-hour urinary calcium** and calculate the **Calcium/Creatinine Clearance Ratio**: $$\text{Ca/Cr Clearance Ratio} = \frac{\text{Urine Ca} \times \text{Serum Cr}}{\text{Serum Ca} \times \text{Urine Cr}}$$
            - **Ratio $<0.01$**: Confirms **Familial Hypocalciuric Hypercalcemia (FHH)** (avoid unnecessary neck surgery).
            - **Ratio $>0.02$** (or urine Ca $>250–400\text{ mg/24 hr}$): Confirms **Primary Hyperparathyroidism**.
    - **iPTH Suppressed ($<10–15\text{ pg/mL}$)**: Indicates non-parathyroid hypercalcemia.
        - _Order_: **PTHrP** (high in Humoral Hypercalcemia of Malignancy), **$25(\text{OH})\text{D}$** (high in Vitamin D toxicity), and **$1,25(\text{OH})_2\text{D}$** (high in sarcoidosis, granulomatous disease, lymphoma).
3. **Step 3: Ancillary Diagnostic & Localizing Studies**:
    - **Serum Electrolytes & Renal Function**: Low phosphate in PHPT or HHM; high phosphate in renal failure or Vitamin D excess; check BUN and Creatinine.
    - **Serum Alkaline Phosphatase**: Elevated in high bone turnover states and osteitis fibrosa cystica.
    - **Malignancy Workup**: Serum and Urine Protein Electrophoresis (SPEP/UPEP) with free light chains (for Multiple Myeloma), Chest X-ray/CT scan, CT abdomen/pelvis.
    - **Parathyroid Localizing Imaging** (if surgery is planned for PHPT): **$^{99m}\text{Tc}$-Sestamibi SPECT scan**, neck ultrasound, or Multiphase 4D-CT.
    - **Bone Density & Skeletal Radiography**: DEXA scan (distal 1/3 radius loss in PHPT), plain X-rays of hands/phalanges, jaw, and skull.

---
### Management & Treatment of Hypercalcemia
#### 1. Emergency Management of Hypercalcemic Crisis ($>14\text{ mg/dL}$ or Severe Symptoms)
Severe hypercalcemia is a life-threatening medical emergency requiring immediate multi-modal treatment.
- **Step 1: Isotonic Saline Rehydration (First & Crucial Step)**:
    - Hypercalcemia causes osmotic diuresis and vomiting, resulting in severe volume depletion (4–6 L deficit).
    - Administer **IV $0.9\%$ Normal Saline** at $200–500\text{ mL/hr}$ (or 2–4 L over 24 hours) to expand intravascular volume, restore GFR, and promote urinary sodium-coupled calcium clearance (calciuresis).
- **Step 2: Forced Diuresis (IV Loop Diuretics)**:
    - Administer **IV Furosemide (Lasix)** ($20–80\text{ mg IV}$) **ONLY AFTER complete volume rehydration** is achieved.
    - Inhibits $\text{Na}^+/\text{K}^+/2\text{Cl}^-$ transport in the thick ascending limb, blocking paracellular calcium reabsorption. _Warning_: Never give diuretics in a dehydrated patient.
- **Step 3: Antiresorptive Therapy (Inhibition of Bone Resorption)**:
    - **IV Bisphosphonates (Mainstay for Sustained Effect)**:
        - **Zoledronic Acid** ($4\text{ mg IV}$ infused over 15 minutes) or **Pamidronate** ($60–90\text{ mg IV}$ infused over 2–4 hours).
        - Inhibits osteoclasts. Onset of action is **24–48 hours**, with maximal calcium lowering occurring within 2–5 days and lasting 2–4 weeks.
    - **Calcitonin (Rapid Bridge Therapy)**:
        - Administer **Salmon Calcitonin** ($4–8\text{ IU/kg SC/IM}$ every 6–12 hours).
        - Has a rapid onset of action (**2–6 hours**) by directly inhibiting osteoclasts and enhancing renal calcium excretion. Because **tachyphylaxis** (receptor downregulation) develops after 24–48 hours, it is used as a temporary bridge until bisphosphonates take effect.
    - **Denosumab**:
        - Subcutaneous monoclonal antibody against RANKL ($120\text{ mg SC}$).
        - Highly effective in hypercalcemia refractory to bisphosphonates or in patients with severe chronic kidney disease where bisphosphonates are contraindicated.
- **Step 4: Glucocorticoids**:
    - **Oral Prednisolone** ($40–60\text{ mg/day}$) or **IV Hydrocortisone** ($100–300\text{ mg/day}$).
    - Specifically indicated for $1,25(\text{OH})_2\text{D}$-mediated hypercalcemia (sarcoidosis, granulomatous disease, lymphoma) and hematologic malignancies (multiple myeloma). Reduces $1\alpha$-hydroxylase production and GI calcium absorption.
- **Step 5: Calcimimetics**:
    - **Cinacalcet** ($30–90\text{ mg}$ orally twice daily): Allosterically activates CaSR on parathyroid cells, suppressing PTH secretion. Used in parathyroid carcinoma, inoperable PHPT, or tertiary hyperparathyroidism in ESRD.
- **Step 6: Hemodialysis**:
    - Indicated in life-threatening hypercalcemia complicated by oliguric renal failure, severe heart failure, or refractory levels ($>18\text{ mg/dL}$) using a low-calcium or calcium-free dialysate.

#### Summary of Hypercalcemia Pharmacotherapy

|Drug / Modality|Onset of Action|Duration of Effect|Primary Mechanism|Key Indications / Notes|
|:--|:--|:--|:--|:--|
|**IV 0.9% Normal Saline**|Hours|During infusion|Volume expansion; restores GFR; promotes renal calciuresis|First-line therapy for all severe hypercalcemia|
|**IV Furosemide**|Hours|During treatment|Blocks TAL $\text{Na}^+/\text{K}^+/2\text{Cl}^-$ and paracellular $\text{Ca}^{2+}$ reabsorption|Given **only after** volume repletion to prevent collapse|
|**IV Zoledronic Acid / Pamidronate**|24–48 hours|2–4 weeks|Potent osteoclast inhibition and apoptosis|Mainstay for long-term control / Malignancy|
|**Calcitonin**|2–6 hours|24–48 hours|Direct osteoclast inhibition; increases renal calcium excretion|Rapid bridge; tachyphylaxis develops quickly|
|**Denosumab**|1–2 days|$>3$ weeks|Inhibits RANKL, blocking osteoclast differentiation|Bisphosphonate-refractory HCM or renal impairment|
|**Glucocorticoids**|Days|Days to weeks|Inhibits $1\alpha$-hydroxylase & GI calcium absorption|Sarcoidosis, Vitamin D excess, Myeloma, Lymphoma|
|**Cinacalcet**|Hours|Variable|CaSR agonist; decreases PTH secretion|Parathyroid cancer, Inoperable PHPT, CKD-MBD|

#### 2. Definitive Management of Chronic Primary Hyperparathyroidism
- **Surgical Parathyroidectomy**: The only curative treatment for PHPT (excision of single adenoma or subtotal/total parathyroidectomy with autotransplantation for hyperplasia).
- **Indications for Surgery in Asymptomatic PHPT**:
    1. Serum total calcium $>1.0\text{ mg/dL}$ ($>0.25\text{ mmol/L}$) above upper limit of normal.
    2. Age $<50$ years.
    3. Bone Mineral Density (BMD) T-score $<-2.5$ at spine, hip, or distal $1/3$ radius, or vertebral fragility fracture.
    4. Estimated GFR $<60\text{ mL/min}$.
    5. 24-hour urinary calcium $>400\text{ mg/day}$ or presence of nephrolithiasis/nephrocalcinosis on imaging.
- **Post-Operative Complication — Hungry Bone Syndrome**:
    - Following parathyroidectomy in patients with severe skeletal disease, sudden withdrawal of PTH causes rapid, massive calcium and phosphate influx into "hungry" demineralized bones.
    - Manifests as acute, severe, prolonged **hypocalcemia, hypophosphatemia, and hypomagnesemia** accompanied by markedly elevated bone-specific alkaline phosphatase.
    - Treated with high-dose IV and oral calcium supplementation alongside active Vitamin D (Calcitriol) and magnesium replacement.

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
