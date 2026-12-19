---
status: pending
tags: []
subject: General Medicine
topic: Endocrine
up: 3
Date: 2026-09-18
Time: 22:19
video link:
---
# Diabetes Mellitus
![[Pathology/Jignotes/Endocrine System/Diabetes Mellitus#Definition|Diabetes Mellitus]]

## Classification of Diabetes Mellitus
According to standard clinical and diagnostic guidelines (such as WHO and ADA), **Diabetes Mellitus (DM)** is classified based on its etiology and underlying pathogenesis into the following main categories:
- **Type 1 Diabetes Mellitus (T1DM)**
	Characterized by pancreatic $\beta$-cell destruction leading to absolute insulin deficiency.
	- **Type 1A (Immune-mediated):** Autoimmune-mediated cell destruction of $\beta$-cells, usually characterized by the presence of islet autoantibodies (e.g., anti-GAD65, anti-insulin, IA-2, or ZnT8).
	- **Type 1B (Idiopathic):** Insulin deficiency with a tendency toward ketosis, but without demonstrable autoimmune markers or HLA association.
- **Type 2 Diabetes Mellitus (T2DM)**
	The most common form, accounting for **90–95% of all cases**.
	- Characterized by a combination of peripheral **insulin resistance**^[quantified by using a test called HOMA-IR(m/c) #pgmedicine , other tests include QUICKI and MITSUDA index] (decreased tissue sensitivity to insulin) and a relative (rather than absolute) deficiency in insulin secretion due to progressive $\beta$-cell dysfunction.
- **Hybrid Form of Diabetes(Type 1.5)**
	Conditions that share features of both major types:
	- **Latent Autoimmune Diabetes in Adults (LADA):** Slowly evolving immune-mediated autoimmune diabetes appearing in adulthood.
	- **Ketosis-Prone Type 2 Diabetes:** Patients presenting with acute ketosis/DKA who subsequently regain $\beta$-cell function and do not require continuous long-term insulin.
- **Other Specific Types (Secondary & Monogenic Diabetes)**
	Hyperglycemia resulting from identified specific underlying causes:
	- **Genetic Defects of $\beta$-cell Function (Monogenic Diabetes):** Includes **Maturity-Onset Diabetes of the Young (MODY)** (such as mutations in _HNF4A_, _GCK_, or _HNF1A_) and **Neonatal Diabetes**.
	- **Genetic Defects in Insulin Action:** Rare mutations affecting insulin receptors or post-receptor pathways (e.g., Type A insulin resistance, leprechaunism, Rabson-Mendenhall syndrome, lipodystrophies).
	- **Diseases of the Exocrine Pancreas (Type 3c):** Generalized pancreatic tissue destruction from pancreatitis, trauma/pancreatectomy, cystic fibrosis, hemochromatosis, or fibrocalculous pancreatopathy.
	- **Endocrinopathies:** Excessive endogenous production of counter-regulatory hormones opposing insulin, such as Acromegaly (growth hormone), Cushing’s syndrome (cortisol), Glucagonoma, Pheochromocytoma (epinephrine), and Hyperthyroidism.
	- **Drug- or Chemical-Induced:** Impairment of insulin secretion or sensitivity caused by medications such as glucocorticoids, thiazide diuretics, calcineurin/mTOR inhibitors, atypical antipsychotics, or phenytoin.
	- **Infections:** Islet cell destruction caused by viral infections such as congenital rubella, cytomegalovirus, or Coxsackievirus B.
	- **Uncommon Immune-Mediated Forms:** Stiff-person syndrome or anti-insulin receptor antibodies.
	- **Other Genetic Syndromes:** Conditions associated with an increased prevalence of diabetes, including Down, Klinefelter, Turner, Wolfram (DIDMOAD), and Prader-Willi syndromes.
- **Gestational Diabetes Mellitus (GDM)**
	- Glucose intolerance or hyperglycemia with onset or first recognition during pregnancy (typically in the 2nd or 3rd trimester) that is not clearly overt pre-existing diabetes.
- **Categories of Increased Risk (Prediabetes)**
	- Intermediate dysglycemic states defined by glucose values higher than normal but below the diagnostic thresholds for diabetes:
		- **Impaired Fasting Glucose (IFG):** Fasting plasma glucose between $100\text{–}125\text{ mg/dL}$ ($5.6\text{–}6.9\text{ mmol/L}$).
		- **Impaired Glucose Tolerance (IGT):** 2-hour post-load plasma glucose during an OGTT between $140\text{–}199\text{ mg/dL}$ ($7.8\text{–}11.1\text{ mmol/L}$).
- **Type 3 Diabetes Mellitus**
	- Alzhiemer's Disease
		- Insulin Degrading Enzyme^[This multi-functional enzyme is responsible for the breakdown and clearance of two main substrates in the brain: **Insulin** and **Amyloid-beta 42 (𝑨𝜷-42)**] unavailability leads to Alzhiemers disease.
		- Type 3c is Pancreatic Diabetes
		- Type 3d is Drug induced diabetes Mellitus
>[!Warning] Flowchart
>How is Insulin Degrading Enzyme linked to Alzhiemer's Disease? #marrow 
```mermaid
	graph TD
    A[Type-3 Diabetes Mellitus] --> B[↑ Insulin Levels]
    
    subgraph IDE [Insulin Degrading Enzyme Role]
        C[IDE Enzyme] -->|Degrades| Insulin
        C -->|Degrades| Abeta[Aβ-42]
    end

    B -->|Occupies & Utilizes| C
    C -->|↓ IDE available for Aβ-42| D[Aβ-42 Accumulation]
    D --> E[Alzheimer's Disease]

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style E fill:#ff9,stroke:#333,stroke-width:2px
    style C fill:#bbf,stroke:#333,stroke-width:2px
```
- **Type 4 Diabetes Mellitus** is also known as MARD
	- Associated with T-Regulatory Cells
## Pathogenesis
![[Pathology/Jignotes/Endocrine System/Diabetes Mellitus#Pathogenesis|Diabetes Mellitus]]
**Defronzo's Ominous Octet**
```mermaid
graph TD
    T2DM["Hyperglycemia / Type 2 Diabetes Mellitus"]

    subgraph Octet ["DeFronzo's Ominous Octet"]
        B["1. Pancreatic β-Cells: Reduced Insulin Secretion"]
        A["2. Pancreatic α-Cells: Increased Glucagon Secretion"]
        L["3. Liver: Increased Hepatic Glucose Production"]
        M["4. Skeletal Muscle: Decreased Glucose Uptake"]
        FAT["5. Adipose Tissue: Increased Lipolysis via HSL"]
        GUT["6. Gastrointestinal Tract: Reduced Incretin Effect"]
        KID["7. Kidney: Increased Glucose Reabsorption via SGLT-2"]
        CNS["8. Brain / CNS: Neurotransmitter Dysfunction & Hyperphagia"]
    end

    B --> T2DM
    A --> T2DM
    L --> T2DM
    M --> T2DM
    FAT --> T2DM
    GUT --> T2DM
    KID --> T2DM
    CNS --> T2DM
```
>[!Reason] 
>How is Adiposity responsible for causing insulin resistance?
```mermaid
graph TD
    A["Central Obesity / Visceral Adipose Tissue Expansion"] --> B["Beta-3 Adrenergic Receptor Activation"]
    B --> C["Increased Lipolysis Mediated by Hormone-Sensitive Lipase (HSL)"]
    C --> D["Excessive Release of Free Fatty Acids (FFAs)"]
    D --> E["FFAs Transported Directly to Liver via Portal Circulation"]

    subgraph Liver ["Hepatic Pathophysiology"]
        E --> F["Excess Hepatic FFA Substrate Flux"]
        F --> G["FFAs Serve as Substrate -> Increased Gluconeogenesis"]
        F --> H["FFAs Enter Mitochondria via Carnitine Palmitoyltransferase-1 (CPT-1)"]
        H --> I["High FFA Load Saturates / Alters CPT-1 Beta-Oxidation Capacity"]
        I --> J["Intracellular Accumulation of Unoxidized Fatty Acyl-CoA & Lipid Intermediates"]
        J --> K["Interference with Hepatic Insulin Signaling"]
    end

    G --> L["Systemic Insulin Resistance & Hyperglycemia"]
    K --> L
```
## Metabolic Changes in Diabetes Mellitus
![[Biochemistry/Jignotes/Regulation Of Blood Glucose/Diabetes Mellitus#Metabolic Changes in Diabetes Mellitus|Diabetes Mellitus]]

## Clinical Features
### Classic Symptoms
When blood glucose levels exceed the renal threshold for glucose reabsorption, osmotic diuresis ensues, leading to the hallmark cardinal symptoms:
- **Polyuria and Nocturia:** Forced osmotic diuresis caused by glycosuria leads to excessive urine output and frequent nighttime urination.
- **Polydipsia and Dry Mouth:** Marked fluid loss via osmotic diuresis triggers intracellular dehydration and severe thirst, prompting excessive fluid intake.
- **Weight Loss Despite Hyperphagia:** Unrestrained lipolysis and muscle proteolysis cause wasting of subcutaneous fat and muscle mass. Patients often experience significant, unexplained weight loss despite an increased appetite or hyperphagia.
- **Fatigue and Muscle Weakness:** Impaired cellular glucose uptake and utilization, combined with muscle catabolism, lead to persistent fatigue, lethargy, and physical weakness.
- **Blurred Vision:** Acute fluctuations in blood glucose alter the lens's water content and osmolarity, causing transient refractive shifts and blurred vision.
- **Mucocutaneous and Genital Infections:** Persistent glycosuria and hyperglycemia impair phagocytic immune responses and foster fungal and bacterial growth. Patients frequently present with **pruritus vulvae** or **vulvovaginitis** in females, **balanitis** in males, or recurrent superficial fungal/bacterial skin infections.
- **Mood Changes and Irritability:** Fluctuating blood glucose concentrations can affect cognitive focus, concentration, and emotional stability.

| Disease                                     | Clinical Picture                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Type 1 Diabetes Mellitus (T1DM)             | Pronounced osmotic symptoms (thirst, polyuria) and marked, rapid weight loss. Because over 80–90% of functional $\beta$-cell capacity is destroyed prior to overt hyperglycemia, endogenous insulin levels are extremely low, creating a strong propensity for **ketonuria** and **diabetic ketoacidosis (DKA)** as the initial presentation.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Type 2 Diabetes Mellitus (T2DM)             | - **Asymptomatic Discovery:** Many patients are completely asymptomatic; the condition is frequently discovered incidentally during routine health screening or employment exams.<br>- **Mild Symptoms:** When present, symptoms are often subtle, consisting of chronic fatigue, malaise, mild nocturia, or recurrent fungal/skin infections rather than florid osmotic distress.<br>- **Physical Markers:** Presence of central obesity, hypertension, dyslipidemia (elevated triglycerides, low HDL), and **acanthosis nigricans**^[indicator various diseases like metabolic syndrome, DM type 2, PCOD and Ca pancreas] (hyperpigmented, velvety skin plaques in flexural folds indicating severe insulin resistance).<br>- **Presence of Complications:** Up to **20–25% of patients already have established microvascular or macrovascular complications** at the time of diagnosis due to prolonged unrecognized hyperglycemia. |
| Latent Autoimmune Diabetes in Adults (LADA) | A slow-onset form of autoimmune T1DM occurring in adults $>30$ years of age. Patients are often lean or normal weight and initially misdiagnosed with T2DM because they do not present with acute ketoacidosis; however, they possess circulating islet autoantibodies (e.g., **anti-GAD65**) and undergo progressive $\beta$-cell failure requiring insulin therapy within a few years.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| Ketosis-Prone Diabetes (Flatbush Syndrome)  | A variant seen predominantly in Black and Hispanic populations. Patients present acutely with severe hyperglycemia and DKA but lack classic autoimmune markers. After resolution of acute glucolipotoxicity with temporary insulin therapy, $\beta$-cell function recovers significantly, allowing successful transition to oral antidiabetic agents or diet alone.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Maturity-Onset Diabetes of the Young (MODY) | Monogenic, autosomal dominant disorders presenting before 25 years of age across at least three consecutive generations:<br>    - _MODY 2 (GCK mutation):_ Causes mild, stable, asymptomatic fasting hyperglycemia present from birth; it rarely progresses or causes microvascular complications and usually requires no treatment.<br>    - _MODY 3 (HNF1A) & MODY 1 (HNF4A):_ Present in adolescence/young adulthood with progressive non-autoimmune $\beta$-cell dysfunction; patients are characteristically hypersensitive to low-dose **sulfonylureas**.<br>    - _MODY 5 (HNF1B):_ Associated with young-onset diabetes, **renal cystic disease**, and congenital genital tract malformations.                                                                                                                                                                                                                                  |

### Presenting Acute Metabolic Emergencies

| Feature | Diabetic Ketoacidosis (DKA) | Hyperglycaemic Hyperosmolar State (HHS) |
| :--- | :--- | :--- |
| **Primary Population** | Type 1 DM (and some T2DM) | Type 2 DM (typically elderly) |
| **Onset Velocity** | Rapid (<24 h to weeks) | Insidious (days to weeks) |
| **Plasma Glucose** | ≥11 mmol/L (250 mg/dL) | >30 mmol/L (600 mg/dL) |
| **Serum Osmolality** | Variable / Mildly High | Severe (>320–350 mOsm/kg) |
| **Ketosis & Acidosis** | Profound (pH <7.3, HCO3 <15) | Minimal / Absent |
| **Dehydration** | Moderate (approx. 6 L) | Severe / Massive (10–12 L) |
| **Breathing Pattern** | Kussmaul (Air Hunger) | Normal / Shallow |
| **Abdominal Pain** | Common (frequent) | Rare |
#### A. Diabetic Ketoacidosis (DKA)
DKA is a medical emergency characterized by the cardinal triad of **hyperglycemia**, **hyperketonaemia/ketonuria**, and **high anion gap metabolic acidosis**.
- **Etiology & Susceptibility**: predominantly in patients with **Type 1 Diabetes Mellitus**, though it is increasingly recognized in patients with **Type 2 Diabetes Mellitus** under severe stress or in specific phenotypes such as **ketosis-prone diabetes** (Flatbush syndrome). 
- **Pathophysiology**: Severe insulin deficiency combined with counter-regulatory hormone excess (**glucagon, catecholamines, cortisol, growth hormone**) stimulates uninhibited lipolysis in adipose tissue. The resulting surge of free fatty acids (FFAs) undergoes hepatic **ketogenesis**, generating acidic ketone bodies (**$\beta$-hydroxybutyrate, acetoacetate, and acetone**) that exceed peripheral metabolic clearance, leading to high anion-gap metabolic acidosis.
- **Clinical Features**: Characterized by a rapid onset (within 24 hours) of osmotic diuresis (polyuria, polydipsia), profound dehydration, weight loss, nausea, vomiting, and **abdominal pain** (which can simulate an acute surgical abdomen). Physical examination reveals tachycardia, hypotension, **Kussmaul breathing** (deep, sighing air hunger), a fruity **acetone breath odor**, hypothermia, and progressive neurological depression ranging from lethargy to coma.
- **Biochemical Triad**: **Hyperglycaemia** (typically $> 11$ mmol/L ($\sim 200$–$250$ mg/dL) or euglycaemic in SGLT2-inhibitor users), **hyperketonaemia** (blood $\beta$-hydroxybutyrate $\ge 3.0$ mmol/L or ketonuria $\ge 2+$), and **metabolic acidosis** (venous pH $< 7.30$ or serum bicarbonate $< 15$–$18$ mmol/L with an elevated anion gap).
- **Fluid & Electrolyte Deficits**: Average adult deficits in moderate DKA include approximately **6 L of water**, **500 mmol of $\text{Na}^+$**, and **350 mmol of $\text{K}^+$**. Although serum potassium may initially appear normal or elevated due to extracellular shifts driven by acidosis and dehydration, total-body potassium stores are severely depleted.
- **Management**: Involves rapid fluid resuscitation using **0.9% normal saline** (switching to 0.45% saline or adding 5%–10% dextrose once blood glucose falls below $14$ mmol/L $250$ mg/dL), continuous **intravenous regular insulin infusion** ($0.1$ U/kg/hr), and cautious **potassium replacement** to prevent life-threatening hypokalaemia as insulin drives potassium back into cells. Rapid overcorrection of glucose and osmolality must be avoided to minimize the risk of **cerebral edema**, particularly in children.
#### B. Hyperglycaemic Hyperosmolar State (HHS)
HHS typically occurs in older patients with T2DM, often precipitated by intercurrent illness (e.g., pneumonia, UTI, stroke, MI) or inadequate fluid access.
- **Etiology & Susceptibility**: HHS occurs primarily in older adults with **Type 2 Diabetes Mellitus** who experience a concurrent illness (e.g., pneumonia, urinary sepsis, myocardial infarction, stroke) combined with restricted fluid intake.
- **Pathophysiology**: Characterized by **relative insulin deficiency**. Residual circulating insulin levels are sufficient to suppress adipose tissue lipolysis and prevent significant hepatic ketogenesis, but inadequate to facilitate peripheral glucose uptake. Consequently, extreme hyperglycaemia develops insidiously over days to weeks, driving an intense **osmotic diuresis** that leads to severe intracellular and extracellular dehydration (fluid deficits often reach **10–12 L**).
- **Biochemical & Clinical Profile**: Severe **hyperglycaemia** (plasma glucose $> 30$ mmol/L $600$ mg/dL), **hyperosmolality** (effective serum osmolality $> 320$ mOsmol/kg), and profound dehydration **without significant ketonaemia or metabolic acidosis**. Neurological symptoms dominate, including marked confusion, lethargy, focal neurological deficits, and coma (typically when osmolality exceeds $340$ mOsmol/kg). Overall mortality in HHS is higher than in DKA (up to 15%–20%), largely due to advanced age and underlying comorbidities.
#### C. Treatment-Related/Iatrogenic Hypoglycemia/
Occurs in patients taking insulin or insulin secretagogues (sulfonylureas):
- **Etiology**: The most frequent acute complication of diabetes therapy, resulting primarily from **exogenous insulin** administration or **insulin secretagogues** (sulfonylureas, glinides).
- **Clinical Features**: Typically defined by a blood glucose $< 3.5$–$3.9$ mmol/L ($63$–$70$ mg/dL) or **Whipple's triad**. Manifests with **autonomic symptoms** (sweating, trembling, palpitations, tachycardia, hunger, anxiety) driven by sympathoadrenal activation, and **neuroglycopenic symptoms** (confusion, drowsiness, slurred speech, incoordination, visual disturbances, seizures, focal neurological deficits, and coma) due to cerebral glucose deprivation.
- **Hypoglycaemia-Associated Autonomic Failure (HAAF)**: Recurrent hypoglycaemic episodes blunt both the counter-regulatory glucagon and epinephrine responses and attenuate warning autonomic symptoms, causing **hypoglycaemia unawareness** and markedly increasing the risk of severe, life-threatening hypoglycaemia.

### Presentation Through Chronic Complications
Long-standing diabetes damages small blood vessels (**microangiopathy**) and large blood vessels (**macroangiopathy**), as well as peripheral and autonomic nerves. Up to a quarter of T2DM patients present initially with one or more of these complications:
```mermaid
graph TD
    %% Nodes
    Root["CHRONIC DIABETIC COMPLICATIONS"]
    
    Micro["MICROVASCULAR & NEUROPATHIC
    • Retinopathy (NPDR, PDR, Macular Edema)
    • Nephropathy (Microalbuminuria → ESRD)
    • Neuropathy (DSPN, Autonomic, Amyotrophy)
    • Diabetic Foot (Neuropathic / Neuro-ischaemic, Charcot)"]
    
    Macro["MACROVASCULAR
    • Coronary Heart Disease (MI, Heart Failure)
    • Cerebrovascular Disease (TIA, Stroke)
    • Peripheral Arterial Disease (Claudication, CLI)"]

    %% Connections
    Root --> Micro
    Root --> Macro
```
```mermaid
graph TD
    %% Nodes
    Root["NON-VASCULAR SYSTEMIC MANIFESTATIONS"]
    
    Inf["INFECTIONS
    • Candidiasis
    • UTIs / Sepsis
    • Mucormycosis
    • Malignant Otitis Externa"]
    
    Derm["DERMATOLOGY
    • Necrobiosis Lipoidica
    • Acanthosis Nigricans
    • Shin Spots
    • Bullae"]
    
    Msk["MUSCULOSKELETAL
    • Cheiroarthropathy
    • Prayer Sign
    • Dupuytren's Contracture
    • Carpal Tunnel Syndrome"]
    
    GiGu["GI / GU
    • Gastroparesis
    • Diarrhea
    • Neurogenic Bladder
    • Erectile Dysfunction"]
    
    Preg["PREGNANCY
    • Caudal Regression Syndrome
    • Fetal Macrosomia
    • Pre-eclampsia"]

    %% Connections
    Root --> Inf
    Root --> Derm
    Root --> Msk
    Root --> GiGu
    Root --> Preg
```
#### A. Ophthalmic Manifestations
- **Pathophysiology**: Hyperglycaemia-induced capillary endothelial damage and pericyte loss lead to retinal capillary occlusion, localized retinal ischaemia, and hyperpermeability. Hypoxia triggers local overexpression of **Vascular Endothelial Growth Factor (VEGF)**, driving abnormal angiogenesis and vascular leakage.
- **Stages of Retinopathy**:
    1. **Non-Proliferative Diabetic Retinopathy (NPDR)**: Characterized by **microaneurysms** (discrete red dots), **dot and blot haemorrhages**, **hard exudates** (waxy lipid deposits with distinct margins), **cotton-wool spots** (fluffy white lesions representing nerve fiber layer micro-infarcts), and **venous beading**.
    2. **Proliferative Diabetic Retinopathy (PDR)**: Marked by **neovascularisation**—the formation of fragile new blood vessels on the retina or optic disc. These vessels easily rupture, causing **vitreous haemorrhage**, fibrovascular proliferation, tractional **retinal detachment**, and **rubeosis iridis** (neovascularisation of the iris leading to secondary glaucoma).
    3. **Clinically Significant Macular Oedema (CSMO)**: Retinal thickening and fluid leakage at or near the macula; it can occur at any stage of NPDR or PDR and is the single most common cause of vision loss in diabetic patients.
- **Other Ocular Manifestations**: Premature/accelerated **cataracts** (including metabolic 'snowflake' opacities), glaucoma, optic neuropathy, cranial nerve palsies (CN III with pupillary sparing, CN IV, CN VI), and retinal vascular occlusions.
- **Screening & Management**: Annual dilated fundus examination or digital retinal photography is essential. Treatment options include **panretinal laser photocoagulation** (for PDR), **intravitreal anti-VEGF injections** (e.g., ranibizumab, for macular edema), and **surgical vitrectomy** (for persistent vitreous haemorrhage or tractional detachment).
#### B. Renal Manifestations (Diabetic Nephropathy / DKD)
Diabetic nephropathy is the primary single cause of end-stage renal failure (ESRF) requiring renal replacement therapy in developed nations.
- **Pathology**: Early changes include **glomerular basement membrane thickening** and mesangial matrix expansion. As glomerulosclerosis progresses, acellular, PAS-positive nodular lesions form within the mesangium, known pathognomonically as **Kimmelstiel-Wilson nodules**^[![Kimelsteil-Wilson Nodules](https://upload.wikimedia.org/wikipedia/commons/b/b9/Nodular_glomerulosclerosis.jpeg)].
- **Natural History & Progression**:
    1. _Hyperfiltration Stage_: Initial intrarenal hypertension and elevated Glomerular Filtration Rate (GFR).
    2. _Incipient Nephropathy_: Appearance of persistent **microalbuminuria** (defined as urinary Albumin-to-Creatinine Ratio ACR $2.5$–$30$ mg/mmol in men and $3.5$–$30$ mg/mmol in women, or $30$–$300$ mg/24 hours), which is undetectable on standard urine dipsticks.
    3. _Overt Nephropathy_: Development of macroalbuminuria ($> 300$ mg/24 hours or dipstick-positive proteinuria), declining GFR, and worsening systemic hypertension.
    4. _End-Stage Renal Disease_: Progressive nephron loss culminate in ESRD requiring hemodialysis, peritoneal dialysis, or renal transplantation.
- **Management & Renoprotection**: Annual screening for microalbuminuria and estimated GFR (eGFR). Glycaemic control and tight blood pressure targets ($< 130$–$140/80$ mmHg) are critical. First-line pharmacotherapy includes **ACE inhibitors** or **Angiotensin II Receptor Blockers (ARBs)**, which reduce intraglomerular capillary pressure. **SGLT2 inhibitors** (e.g., empagliflozin, dapagliflozin) provide profound renoprotection by reducing hyperfiltration, slowing CKD progression, and halving the risk of ESRD.
#### C. Neurological Manifestations (Diabetic Neuropathy)
Affects 50%–90% of patients with long-standing diabetes and involves somatic and autonomic peripheral nerves.
- **Distal Symmetrical Polyneuropathy (DSPN)**: The classic, most common form. Presents in a length-dependent **'glove-and-stocking' distribution** with tingling, numbness, burning nocturnal pain, hyperaesthesia, loss of vibration, temperature, and pinprick sensation, accompanied by diminished or absent ankle tendon reflexes. Sensory loss leads to loss of protective sensation (LOPS), predisposing to foot trauma and ulceration.
- **Autonomic Neuropathy**:
    - _Cardiovascular_: Resting tachycardia, fixed heart rate, loss of respiratory heart rate variability, and **postural hypotension** (drop in systolic BP $\ge 30$ mmHg on standing). Associated with silent myocardial ischaemia and elevated risk of sudden cardiac death.
    - _Gastrointestinal_: **Diabetic gastroparesis** (delayed gastric emptying causing early satiety, nausea, persistent vomiting, abdominal bloating) and altered bowel motility (**nocturnal diarrhea** alternating with constipation).
    - _Genitourinary_: **Diabetic cystopathy** (impaired bladder sensation, urinary hesitancy, reduced voiding frequency, overflow incontinence, recurrent UTIs) and **erectile dysfunction** (affecting up to 75% of diabetic men).
    - _Sudomotor_: Anhidrosis of the feet (causing dry, cracked skin susceptible to infection) and gustatory hyperhidrosis of the head/neck.
- **Asymmetrical Motor Neuropathy (Diabetic Amyotrophy / Lumbosacral Radiculoplexus Neuropathy)**: Presents with severe pain in the hip, thigh, and lumbar region, followed by progressive weakness and marked wasting of proximal lower-limb muscles (quadriceps, iliopsoas) and absent knee reflexes. Accompanied by severe weight loss (**neuropathic cachexia**); results from acute microvascular infarction of the lumbosacral plexus.
- **Mononeuropathies**: Isolated cranial nerve palsies (CN III, IV, VI, VII) or peripheral nerve compression syndromes (e.g., carpal tunnel syndrome involving the median nerve).
#### D. Diabetic Foot
A leading cause of hospital admissions and non-traumatic lower-extremity amputations.
- **Pathophysiology**: Result of a tri-fold interplay between **sensory neuropathy** (loss of protective sensation leading to unrecognized mechanical trauma), **motor neuropathy** (atrophy of intrinsic foot muscles causing clawing of toes, prominent metatarsal heads, and abnormal pressure loads), **autonomic neuropathy** (dry, fissured skin due to lack of sweating), and **peripheral arterial disease (PAD)**, complicated by secondary bacterial infection.
- **Ulcer Categories**:
    - _Neuropathic Ulcers_: Typically occur on plantar pressure points (under metatarsal heads), surrounded by callus; foot is warm with palpable pulses.
    - _Neuro-ischaemic Ulcers_: Typically occur on foot margins, heels, or tips of toes; painful, foot is cold and pale/cyanotic with absent peripheral pulses.
- **Charcot Neuro-arthropathy**: Non-infective, destructive inflammation of neuropathic joints triggered by minor trauma. Leads to joint dislocation, bone fragmentation, and structural collapse, resulting in a characteristic **'rocker-bottom' foot deformity**.
- **Management**: Multidisciplinary care involving routine risk screening (10-g monofilament and pedal pulse palpation), podiatric callus debridement, specialized orthotic footwear, prompt broad-spectrum antibiotics for ulcer infections, surgical debridement, vascular revascularization (angioplasty/bypass), and amputation when extensive tissue necrosis or intractable ischaemia occurs.
#### E. Macrovascular Disease
- **Coronary Artery Disease (CAD):** Accelerated atherosclerosis presenting as angina or myocardial infarction. Notably, due to cardiac autonomic denervation, diabetic patients frequently present with **painless or "silent" myocardial infarction**, exhibiting atypical features such as sudden dyspnea, nausea, fatigue, or unexplained heart failure rather than classic substernal chest pain.
- **Peripheral Arterial Disease (PAD):** Claudication in calves or buttocks, cold extremities, rest pain, absent pedal pulses, and digital ischemic gangrene.
- **Cerebrovascular Disease:** Transient ischemic attacks (TIAs) and ischemic strokes.
#### F. Cutaneous Manifestations
- **Necrobiosis Lipoidica:** Characteristic shiny, atrophic, yellowish-brown plaques with prominent surface telangiectasia on the shins (anterior tibiae), prone to slow-healing ulceration. More than 85% of individuals with this lesion have or will develop diabetes.
- **Diabetic Dermopathy ("Shin Spots"):** Hyperpigmented, light-brown, atrophic macules/papules on the shins following minor trauma.
- **Granuloma Annulare & Diabetic Bullae:** Asymptomatic annular dermal nodules or clear, non-inflammatory bullae (bullosis diabeticorum) on extremities.
- **Lipodystrophy:** Subcutaneous fat hypertrophy (lipoatrophy or lipohypertrophy) at unrotated insulin injection sites.
#### G. Pregnancy-Related Complications
- **Maternal Hyperglycaemia in Early Pregnancy (Organogenesis)**: Significantly increases the risk of spontaneous abortion and congenital malformations (cardiac, renal, neural tube defects), most characteristically **caudal regression syndrome** (sacral agenesis).
- **Late Pregnancy & Fetal Risks**: Fetal hyperinsulinemia driven by maternal hyperglycaemia causes **fetal macrosomia**, hydramnios, shoulder dystocia, birth trauma, and neonatal hypoglycaemia/hyperbilirubinemia.
- **Maternal Risks**: Rapid acceleration of pre-existing **diabetic retinopathy** and **nephropathy**, pre-eclampsia, and a 3- to 4-fold increase in perinatal mortality.
#### H. Musculoskeletal Complications
- **Limited Joint Mobility (Cheiroarthropathy)**: Painless stiffness of hand joints; demonstrated by the **'prayer sign'** (inability to flatten palmar surfaces of fingers together completely).
- **Dupuytren's Contracture**: Nodular palmar fascial thickening causing flexion deformities of digits.
- **Carpal Tunnel Syndrome**: Entrapment neuropathy of the median nerve at the wrist.
- **Trigger Finger** (flexor tenosynovitis) and Diffuse Idiopathic Skeletal Hyperostosis (DISH).

| Factors                                                   | Type 1 DM                 | Type 2 DM |
| :-------------------------------------------------------- | :------------------------ | :-------- |
| **Age**                                                   | Younger                   | Older     |
| **Weight**                                                | Thinner (d/t weight loss) | Obese     |
| **Family history**                                        | Rare                      | Common    |
| **Symptoms**                                              | Osmotic symptoms          | Variable  |
| **DKA**                                                   | Common                    | Rare      |
| **C-Peptide**                                             | Low                       | Higher    |
| **Acanthosis Nigricans**                                  | Absent                    | Present   |
| **Dyslipidemia**                                          | Absent                    | Present   |
| **Hyperuricemia**                                         | Absent                    | Present   |
| **PCOS**                                                  | Rare                      | Present   |
| **Antibodies**                                            | Present                   | Absent    |
| **HLA association**                                       | Stronger                  | Weaker    |
| **HLA DR3/4**                                             | Present                   | Absent    |
| **Genetic factor association**                            | Weaker                    | Stronger  |
| **Risk of developing DM if:** <br>Either parent has DM    | 5%                        | 25%       |
| **Risk of developing DM if:**<br>Both parents has DM      | 15%                       | 40%       |
| **Risk of developing DM if:**<br>Twin to twin concordance | 40%                       | 70-90%    |

## Diagnostic Criteria
```mermaid
graph TD
    A[DIABETES] --> B{≥ 1 out of 4 Criteria Met}
    B --> C[HbA1c<br/>≥ 6.5%]
    B --> D[Fasting Plasma Glucose<br/>≥ 126 mg/dL]
    B --> E[2hr Postprandial Plasma Glucose<br/>75mg glucose ≥ 200 mg/dL]
    B --> F[Random Blood Sugar<br/>RBS ≥ 200 mg/dL]
    F & C & D & E --> G[+ Clinical Symptoms]
    G --> H[Polyuria]
    G --> I[Polydipsia]
    G --> J[Weight Loss]
    subgraph Mechanism [Osmotic Mechanism]
        K[↑ Glucose] --> L[Hyperosmotic State]
        L -->|Draws water from cells| H
        L -->|Draws water from cells| I
    end
    subgraph WeightLoss [Weight Loss Drivers]
        J --> M[↓ Effective Volume Depletion]
        J --> N[↑ Catabolic Effect]
    end
```

### 1. Standard Diagnostic Criteria for Overt Diabetes Mellitus
Overt diabetes mellitus is confirmed when **any one** of the following four laboratory criteria is met:
1. **Fasting Plasma Glucose (FPG) $\ge 7.0\text{ mmol/L}$ ($126\text{ mg/dL}$)**.
    - **Fasting** is defined as the complete absence of caloric intake for **at least 8 hours**.
2. **2-Hour Post-Load Plasma Glucose $\ge 11.1\text{ mmol/L}$ ($200\text{ mg/dL}$)** during an **Oral Glucose Tolerance Test (OGTT)**.
    - The test must be performed following standard preparation, including an unrestricted carbohydrate diet for 3 days prior, overnight fasting for at least 8 hours, and administration of an oral drink containing the equivalent of **$75\text{ g}$ of anhydrous glucose** dissolved in water.
3. **Glycated Hemoglobin ($\text{HbA}_{1\text{c}}$) $\ge6.5\%$ ($48\text{ mmol/mol}$)**.
    - The assay must be standardized using an IFCC-aligned / National Glycohemoglobin Standardization Program (NGSP) accredited laboratory method.
    - $\text{HbA}_{1\text{c}}$ is sometimes falsely elevated in conditions like Splenectomy, CKD, Anemia(vit B12/Iron deficency)
4. **Random Plasma Glucose (RPG) $\ge 11.1\text{ mmol/L}$ ($200\text{ mg/dL}$)** in a patient presenting with **classic symptoms of hyperglycemia** or **hyperglycemic crisis**.
    - Classic symptoms include **polyuria** (frequent urination), **polydipsia** (excessive thirst), **unexplained weight loss**, and **blurred vision**.
    - "Random" is defined as any time of day without regard to the time since the last meal.
### 2. Confirmatory Testing Rules & Methodological Requirements
- **Confirmatory Testing in Asymptomatic Patients**: In the absence of unequivocal hyperglycemia accompanied by acute metabolic crisis (such as diabetic ketoacidosis), a single abnormal laboratory test result in an asymptomatic patient is insufficient for diagnosis. **Two abnormal test results are required** to confirm diabetes. These can be obtained from two separate blood samples drawn at the same time or by repeating the abnormal test on a different day.
- **Venous Plasma vs. Capillary Blood**: Diabetes **must be diagnosed using laboratory-measured venous plasma glucose**. Capillary blood glucose values obtained via portable fingerstick meters are used for day-to-day monitoring, but **must not be used for formal diagnosis**. Similarly, point-of-care $\text{HbA}_{1\text{c}}$ devices are not approved for diagnostic classification.
- **Clinical Limitations of $\text{HbA}_{1\text{c}}$ Testing**: $\text{HbA}_{1\text{c}}$ measures average glycemia over the preceding 2 to 3 months based on erythrocyte lifespan. Therefore, **$\text{HbA}_{1\text{c}}$ should NOT be used to diagnose diabetes** under the following conditions:
    - **Rapid or acute onset of diabetes** (e.g., suspected rapid-onset Type 1 DM).
    - **Pregnancy** (due to altered red cell turnover).
    - Conditions affecting red blood cell turnover or hemoglobin integrity, such as severe anemia, recent blood transfusion, reticulocytosis, hemoglobinopathies, or end-stage renal failure/uremia. In these circumstances, venous blood glucose criteria (FPG or OGTT) must be utilized.
### 3. Diagnostic Criteria for Pre-Diabetes (Impaired Glucose Homeostasis)
Pre-diabetes identifies individuals with blood glucose levels above normal but below the threshold for overt diabetes. While carrying a low immediate risk of microvascular complications, pre-diabetes indicates a high long-term risk of developing Type 2 DM and cardiovascular disease.
Pre-diabetes is classified into three diagnostic categories:
1. **Impaired Fasting Glucose (IFG)**:
    - **WHO / NICE Criteria**: Fasting Plasma Glucose of **$6.1\text{ to }6.9\text{ mmol/L}$ ($110\text{ to }125\text{ mg/dL}$)**.
    - **ADA Criteria**: Fasting Plasma Glucose of **$5.6\text{ to }6.9\text{ mmol/L}$ ($100\text{ to }125\text{ mg/dL}$)**.
2. **Impaired Glucose Tolerance (IGT)**:
    - Fasting Plasma Glucose $< 7.0\text{ mmol/L}$ ($126\text{ mg/dL}$) **AND** a 2-hour Post-Load Plasma Glucose of **$7.8\text{ to }11.0\text{ mmol/L}$ ($140\text{ to }199\text{ mg/dL}$)** during a $75\text{ g}$ OGTT.
3. **Pre-Diabetes $\text{HbA}_{1\text{c}}$**:
    - **ADA Criteria**: $\text{HbA}_{1\text{c}}$ of **$5.7\%\text{ to }6.4\%$ ($39\text{ to }47\text{ mmol/mol}$)**.
    - **NICE Criteria (UK)**: $\text{HbA}_{1\text{c}}$ of **$4.2\%\text{ to }4.7\%$ ($42\text{ to }47\text{ mmol/mol}$)**.
**Other Diagnostic Criteria**
Clinical Features + Young Age $\rightarrow$ check for fasting c peptide levels
- if fasting C peptide is high  $\rightarrow$ Check anti-body $\rightarrow$ +ve $\rightarrow$ TIDM
- if fasting C peptide is low and antobody is positive $\rightarrow$ LADA
- if fasting C peptide is absent $\rightarrow$ T2DM/MODY
## Management of Diabetes Mellitus
### 1. Therapeutic Goals & Glycemic Targets
The primary aims of diabetes management are to relieve symptoms of hyperglycemia, prevent or delay microvascular and macrovascular complications, and optimize long-term quality of life.
- **Capillary Blood Glucose Targets**:
    - **Fasting / Preprandial Glucose**: **4.0–7.0 mmol/L (72–126 mg/dL)**.
    - **2-Hour Postprandial Glucose**: **4.0–8.0 mmol/L (72–144 mg/dL)** or **< 10.0 mmol/L (< 180 mg/dL)**.
- **Individualized HbA1c Targets**:
    - **Standard Target**: An HbA1c target of **≤ 48 mmol/mol (6.5%)** or **< 7.0%** is appropriate early in the disease course for non-pregnant adults, particularly those managed with lifestyle or 1–2 oral agents without significant hypoglycemia risk.
    - **Relaxed Target**: An HbA1c target of **58 mmol/mol (7.5%)** or **< 8.0% (64 mmol/mol)** is recommended for older patients, individuals with established cardiovascular disease, severe comorbidities, limited life expectancy, or a high risk of hypoglycemia.
    - **Pediatric Target**: In children and adolescents with Type 1 DM, the recommended target is **< 53 mmol/mol (7.0%)**.
- **Continuous Glucose Monitoring (CGM) Targets**:
    - **Time in Range (70–180 mg/dL / 3.9–10.0 mmol/L)**: **> 70%**.
    - **Time Below Range (< 70 mg/dL / 3.9 mmol/L)**: **< 4%**.
- **Cardiovascular Risk Targets**:
    - **Blood Pressure**: Target **< 130–140/70–80 mmHg** depending on risk factors and nephropathy status.
    - **Lipids**: Total cholesterol **< 4.0 mmol/L (150 mg/dL)** and LDL cholesterol **< 2.0 mmol/L (75 mg/dL)**. Statin therapy is recommended for all patients with Type 2 DM aged **> 40 years**, regardless of baseline cholesterol levels.
    - Leading of death in DM #pgmedicine 
    - Sudden death in DM is due to **Silent MI** #pgmedicine 
### 2. Lifestyle Management & Patient Education
Structured **Diabetes Self-Management Education and Support (DSMES)** delivered by a multidisciplinary team (physicians, dietitians, specialist nurses, podiatrists) is foundational to diabetes care.
- **Medical Nutrition Therapy (MNT)**:
    - **Carbohydrates**: Dietary intake should emphasize low Glycemic Index (GI) complex starches (such as oats, basmati rice, noodles, beans, and lentils) that produce a gradual postprandial glucose rise, while limiting refined sugars. Non-milk extrinsic sugars should be restricted to **< 11%** or total carbohydrates to **< 50%** of total energy intake. In Type 1 DM, carbohydrate counting (such as the DAFNE method) enables accurate premeal insulin dosing.
    - **Fats & Sodium**: Limit total dietary fat to **< 35% of total energy** (< 10% saturated fat), preferring monounsaturated and polyunsaturated fats (e.g., Mediterranean eating pattern). Restrict sodium intake to **< 6 g of salt per day**.
    - **Alcohol**: Consume only in moderation and strictly alongside carbohydrate-containing food, as alcohol suppresses hepatic gluconeogenesis and can precipitate severe or prolonged hypoglycemia.
- **Weight Management**:
    - A weight loss of **5%–10%** in overweight or obese patients substantially enhances insulin sensitivity, improves HbA1c, and lowers cardiovascular risk. A daily caloric deficit of **500–750 kcal/day** is recommended.
    - **Bariatric / Metabolic Surgery** (e.g., Roux-en-Y gastric bypass, sleeve gastrectomy) can induce marked weight loss, drastic glycemic improvement, and diabetes remission in motivated patients with **BMI ≥ 35–40 kg/m²**.
- **Physical Activity**:
    - Adults should build up to at least **150 minutes per week of moderate-intensity aerobic exercise** or **75 minutes per week of vigorous exercise**, spread across at least 3 days per week with no more than 2 consecutive days without exercise.
    - Resistance training should be performed 2–3 times per week, and prolonged sedentary behavior (**> 90 minutes**) should be avoided.
![[Pharmacology/Jignotes/Anti-Diabetic Drugs And Glucagon/Diabetes Mellitus#Diabetes Management|Diabetes Mellitus]]
---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
