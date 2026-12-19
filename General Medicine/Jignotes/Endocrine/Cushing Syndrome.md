---
status: pending
tags: []
subject: General Medicine
topic: Endocrine
up: 5
Date: 2026-10-13
Time: 22:38
video link:
---
# Cushing Syndrome (Hypercortisolism)
**Cushing Syndrome** encompasses the clinical and metabolic abnormalities resulting from chronic, excessive systemic exposure to glucocorticoids (cortisol) regardless of the underlying cause.
### The Hypothalamic-Pituitary-Adrenal (HPA) Axis
Under normal physiological conditions, cortisol secretion is tightly regulated by a multi-tiered neuroendocrine feedback loop:
1. **Hypothalamus:** Secretes Corticotropin-Releasing Hormone (CRH) and Arginine Vasopressin (AVP) into the hypophyseal portal system in response to biological circadian rhythms and physiological stress.
2. **Anterior Pituitary:** CRH binds to corticotroph receptors, stimulating the cleavage of Pro-opiomelanocortin (POMC) to synthesize and release Adrenocorticotropic Hormone (ACTH).
3. **Adrenal Cortex:** ACTH acts on the _zona fasciculata_ and _zona reticularis_ via Melanocortin-2 Receptors ($MC_2R$) to stimulate glucocorticoid (cortisol) and adrenal androgen production.
4. **Negative Feedback:** Circulating cortisol exerts direct negative feedback inhibition on both hypothalamic CRH neurons and pituitary corticotrophs, suppressing further ACTH release.
## Pathophysiologic Alterations in Hypercortisolism
Excess circulating cortisol disrupts intermediary metabolism and systemic physiology across multiple tissue compartments:
- **Carbohydrate Metabolism:** Cortisol accelerates hepatic gluconeogenesis and inhibits peripheral glucose uptake in skeletal muscle and adipose tissue, leading to hyperinsulinemia, insulin resistance, glucose intolerance, and secondary diabetes mellitus ("Adrenal Diabetes").
- **Protein Metabolism:** Severe, generalized protein catabolism causes wasting of skeletal muscle (type II fast-twitch myofibril atrophy), breakdown of dermal collagen, thinning of skin, and capillary fragility.
- **Fat Metabolism:** Increased lipolysis in peripheral tissues with concomitant central fat redistribution due to localized differences in glucocorticoid receptor density and insulin sensitivity, leading to centripetal adiposity.
- **Mineralocorticoid Cross-Reactivity:** Excess cortisol overwhelms the local inactivating capacity of renal $11\beta$-Hydroxysteroid Dehydrogenase Type 2 ($11\beta\text{-HSD}2$), binding directly to mineralocorticoid receptors ($\text{MR}$) in the distal nephron to induce sodium retention, volume expansion, and urinary potassium wasting.

---

## 2. Etiology & Classification

Endogenous Cushing syndrome is classified primarily based on whether cortisol hypersecretion is driven by excess ACTH (**ACTH-Dependent**) or is autonomous and independent of ACTH stimulation (**ACTH-Independent**).

```mermaid
graph TD
    %% Node Definitions
    A([Cushing Syndrome])
    
    %% Primary Branches
    B(ACTH-Dependent<br>~80-90%)
    C(ACTH-Independent<br>~10-20%)
    D(Exogenous / Iatrogenic)
    
    %% ACTH-Dependent Sub-types
    B1[Cushing Disease<br>70-75%]
    B2[Ectopic ACTH<br>10-15%]
    B3[Ectopic CRH<br>&lt;1%]
    
    %% ACTH-Independent Sub-types
    C1[Adrenal Adenoma<br>10-15%]
    C2[Adrenal Carcinoma<br>5%]
    C3[Nodular Hyperplasia<br>PPNAD / PBMAH]
    
    %% Exogenous Sub-types
    D1[Systemic Steroids]
    D2[Inhaled / Topical Steroids]

    %% Hierarchy/Connections
    A --> B
    A --> C
    A --> D
    
    B --> B1
    B --> B2
    B --> B3
    
    C --> C1
    C --> C2
    C --> C3
    
    D --> D1
    D --> D2

    %% Visual Themes & Styling
    style A fill:#f9f9f9,stroke:#333,stroke-width:2px
    style B fill:#e6f3ff,stroke:#0066cc,stroke-width:1.5px
    style C fill:#fff2e6,stroke:#cc6600,stroke-width:1.5px
    style D fill:#f2eae6,stroke:#663300,stroke-width:1.5px
    
    classDef subNode fill:#ffffff,stroke:#555,stroke-width:1px;
    class B1,B2,B3,C1,C2,C3,D1,D2 subNode;
```

### 1. Exogenous (Iatrogenic) Cushing Syndrome
- **Most common overall cause** of cushingoid clinical presentation in clinical practice.
- Arises from prolonged systemic, inhaled, topical, intra-articular, or rectal administration of synthetic glucocorticoids (e.g., prednisone, dexamethasone).
- Exogenous glucocorticoids exert negative feedback on the HPA axis, suppressing endogenous CRH and ACTH release, which leads to **bilateral adrenocortical atrophy**.
### 2. ACTH-Dependent Cushing Syndrome ($\approx 80-90\%$ of endogenous cases)
- **Cushing Disease (Pituitary ACTH-secreting Adenoma):** Accounts for $\sim 70-75\%$ of endogenous cases. Caused by a pituitary corticotroph microadenoma ($<10\text{ mm}$, $90\%$) or macroadenoma ($>10\text{ mm}$, $10\%$). Shows partial responsiveness to high-dose glucocorticoid feedback. Predominantly affects females (female-to-male ratio $4:1$).
- **Ectopic ACTH Syndrome:** Accounts for $\sim 10-15\%$ of cases. Unregulated ACTH hypersecretion from non-pituitary neuroendocrine neoplasms, most commonly **small cell lung carcinoma (SCLC)**, bronchial carcinoids, thymic carcinoids, pancreatic islet cell tumors, pheochromocytoma, and medullary thyroid carcinoma.
- **Ectopic CRH Syndrome:** Extremely rare ($<1\%$). Tumor secretes CRH, driving pituitary corticotroph hyperplasia and secondary ACTH excess.
### 3. ACTH-Independent Cushing Syndrome ($\approx 10-20\%$ of endogenous cases)
- **Adrenocortical Adenoma:** Accounts for $\sim 10-15\%$ of cases. Autonomous cortisol secretion by a benign, unilateral adrenal neoplasm; high cortisol levels suppress pituitary ACTH, causing atrophy of the non-neoplastic contralateral adrenal gland.
- **Adrenocortical Carcinoma (ACC):** Accounts for $\sim 5\%$ of cases. Large, invasive, malignant tumors ($>5\text{ cm}$) that inefficiently synthesize excess cortisol along with androgenic precursors (e.g., DHEA-S), presenting with rapid onset virilization. Most common cause in young children.
- **Primary Bilateral Macronodular Adrenal Hyperplasia (PBMAH):** Multiple large non-pigmented nodules ($1-4\text{ cm}$) autonomously secreting cortisol, frequently associated with aberrant ectopic G-protein-coupled receptor expression (e.g., GIP, vasopressin, $\beta$-adrenergic, LH receptors).
- **Primary Pigmented Nodular Adrenal Disease (PPNAD):** Small, dark, pigmented micronodules ($<3\text{ mm}$) containing lipofuscin. Component of **Carney Complex** (associated with cardiac myxomas, spotty skin hyperpigmentation/lentigines, and blue nevi) linked to $PRKAR1A$ germline mutations.
- **McCune-Albright Syndrome:** Somatic activating mutations in $GNAS1$ ($G_s\alpha$ subunit) causing constitutive activation of adenylyl cyclase, leading to adrenal hyperfunction alongside polyostotic fibrous dysplasia and café-au-lait spots.
### 4. Pseudo-Cushing Syndrome
- Non-neoplastic conditions presenting with clinical overlap and mild hypercortisolism (loss of normal circadian variation or impaired dexamethasone suppression) due to physiological overactivation of the HPA axis.
- Etiologies: Major depressive disorder, chronic alcohol abuse, morbid obesity, unmanaged diabetes mellitus, and polycystic ovary syndrome (PCOS).

| Parameter                     | Cushing Disease                | Ectopic ACTH Syndrome                   | Adrenal Adenoma / Carcinoma     |
| :---------------------------- | :----------------------------- | :-------------------------------------- | :------------------------------ |
| **Primary Lesion**            | Pituitary Corticotroph Adenoma | Non-pituitary Tumor (SCLC, Carcinoid)   | Autonomous Adrenal Neoplasm     |
| **Relative Frequency**        | $\sim 70-75\%$                 | $\sim 10-15\%$                          | $\sim 15-20\%$                  |
| **Female : Male Ratio**       | $4:1$                          | $1:1$ or Male > Female                  | $4:1$ (Adenoma)                 |
| **Basal Plasma ACTH**         | Normal to Moderately Elevated  | Markedly Elevated ($>100\text{ pg/mL}$) | Suppressed ($<10\text{ pg/mL}$) |
| **High-Dose Dex Suppression** | $\ge 50\%$ Suppression         | No Suppression ($<50\%$)                | No Suppression ($<50\%$)        |
|**CRH Stimulation Test**|Positive ($\uparrow$ ACTH / Cortisol)|Negative (No response)|Negative (No response)|
|**Contralateral Adrenal State**|Bilateral Diffuse Hyperplasia|Bilateral Diffuse/Nodular Hyperplasia|Contralateral Cortical Atrophy|

---
## Clinical Features & Systemic Manifestations
The clinical signs of Cushing syndrome stem from systemic tissue exposure to elevated levels of circulating cortisol, mineralocorticoid precursors, and adrenal androgens.
#### 1. Body Fat & Musculoskeletal System
- **Centripetal / Truncal Obesity:** Selective adipose deposition on the trunk and abdomen with relative sparing and wasting of distal extremities ("lemon on matchsticks" habitus).
- **Facial Plethora & "Moon Face":** Rounded, hyperemic facial appearance secondary to facial subcutaneous fat accumulation and polycythemia.
- **"Buffalo Hump" & Supraclavicular Fat Pads:** Adipose accumulation over the dorsocervical spine and supraclavicular fossae.
- **Proximal Myopathy:** Catabolic muscle wasting predominantly affecting the pelvic girdle and proximal thigh muscles (gluteal, quadriceps), causing profound difficulty rising from a chair or climbing stairs without arm support.
- **Osteoporosis & Bone Fragility:** Cortisol inhibits osteoblast function, stimulates osteoclasts, decreases intestinal calcium absorption, and increases renal calcium excretion. Leads to osteopenia, vertebral compression fractures, loss of height, and pathological fractures. In pediatric populations, **growth failure / velocity deceleration** combined with excessive weight gain is pathognomonic.
#### 2. Dermatological Manifestations
- **Skin Thinning & Fragility:** Inhibition of dermal fibroblast proliferation and type I collagen synthesis produces thin, fragile, "cigarette-paper" skin.
- **Broad Violaceous Striae:** Deep red-purple abdominal, flank, thigh, and axillary stretch marks wider than $1\text{ cm}$ resulting from dermal elastic fiber rupture under mechanical stretch.
- **Easy Bruisability & Ecchymoses:** Microvascular capillary fragility leading to spontaneous ecchymoses following minimal trauma.
- **Steroid Acne & Hyperpigmentation:** Monomorphic papular acne lacks comedones. Cutaneous hyperpigmentation over knuckles, scars, and mucosal surfaces occurs **exclusively in ACTH-dependent etiologies** (especially ectopic ACTH) due to $\alpha$-MSH sequence cross-reactivity.
#### 3. Cardiovascular & Renal System
- **Systemic Diastolic Hypertension:** Present in $75-85\%$ of patients. Mechanism involves mineralocorticoid receptor binding by excess cortisol, enhanced vascular reactivity to catecholamines, and upregulated hepatic angiotensinogen synthesis.
- **Hypokalemic Metabolic Alkalosis:** Severe hypokalemia and metabolic alkalosis are highly characteristic of **ectopic ACTH syndrome** and adrenocortical carcinoma, where extreme cortisol levels saturate renal $11\beta\text{-HSD}2$.
- **Hypercoagulability:** Increased plasma factor VIII and von Willebrand factor with suppressed fibrinolysis increases the risk of deep vein thrombosis (DVT) and pulmonary embolism (PE).
#### 4. Metabolic & Endocrine Disturbances
- **Impaired Glucose Tolerance & Diabetes:** Enhanced gluconeogenesis and glycogenolysis cause secondary diabetes mellitus in $20-50\%$ of patients.
- **Hyperandrogenism (in Females):** Excessive adrenal androgen secretion (e.g., androstenedione, DHEA-S) causes facial hirsutism, oily skin, male-pattern alopecia, and inflammatory acne. Severe virilization (clitoromegaly, voice deepening) strongly signals an **adrenocortical carcinoma**.
- **Gonadal Dysfunction:** Cortisol-mediated suppression of central GnRH release leads to hypogonadotropic hypogonadism, causing oligomenorrhea/amenorrhea and infertility in females, and erectile dysfunction, testicular atrophy, and loss of libido in males.
#### 5. Neuropsychiatric & Immunological Alterations
- **Neuropsychiatric Disturbances:** Occur in up to $70-80\%$ of cases, ranging from emotional lability, irritability, insomnia, and anxiety to major depressive disorder, mania, and frank "steroid psychosis".
- **Immune Suppression:** Cortisol inhibits $NF\text{-}\kappa{B}$ transcription, decreases cytokine synthesis (IL-1, IL-2, IL-6, TNF-$\alpha$), and induces lymphopenia and eosinopenia. Patients show marked vulnerability to opportunistic bacterial, fungal, and viral infections with muted inflammatory responses.

**MNEMONIC FOR CLINICAL FEATURES: "CUSHINGOID"**
 C - Cataracts & Central adiposity (Buffalo hump, Moon face)
 U - Unexpected bone loss (Osteoporosis, compression fractures)
 S - Striae (Broad, purple >1 cm) & Skin thinning
 H - Hypertension & Hirsutism
 I - Immunosuppression & Infections (Opportunistic)
 N - Neuropsychiatric distress (Depression, mania, psychosis)
 G - Glucose intolerance & Glycosuria (Adrenal Diabetes)
 O - Oligomenorrhea / Amenorrhea & Obesity
 I - Impaired wound healing & Easy ecchymoses/bruising
 D - DVT / Thromboembolism risk & Distal limb wasting (Proximal myopathy)

---

## Diagnostic Workup & Screening Strategy
The evaluation of suspected Cushing syndrome is structured as a mandatory two-step paradigm:
1. **Confirmation of Endogenous Hypercortisolism** (Establishing the diagnosis).
2. **Etiological Differential Diagnosis & Localization** (Determining the anatomical source).

```mermaid
flowchart TD
    %% Node Definitions
    A([Clinical Suspicion of Cushing Syndrome])
    B[Exclude Exogenous Glucocorticoid Intake]
    
    %% Screening Cluster
    subgraph Screening ["Screening Phase (At least 2 abnormal required)"]
        C1["24-hour Urinary<br>Free Cortisol"]
        C2["1-mg Overnight Dex<br>Suppression Test"]
        C3["Late-Night Salivary<br>Cortisol"]
    end
    
    D([Endogenous Hypercortisolism Confirmed])
    E{"Measure Plasma ACTH Level"}
    
    %% Left Branch: ACTH-Independent
    F1["ACTH < 10 pg/mL<br>(Suppressed)"]
    G1["ACTH-Independent Cause"]
    H1["CECT Adrenal Glands"]
    I1["Adrenal Adenoma<br>(Unilateral mass)"]
    I2["Adrenal Carcinoma<br>(Large mass, >5 cm)"]
    
    %% Right Branch: ACTH-Dependent
    F2["ACTH > 15–20 pg/mL<br>(Elevated / Normal)"]
    G2["ACTH-Dependent Cause"]
    H2{"Perform HDDST<br>(High-Dose Dex Suppression)"}
    
    J1["≥50% Suppression"]
    K1["Cushing Disease"]
    L1["Pituitary MRI"]
    M1["Consider BIPSS<br>(Bilateral Inferior Petrosal Sinus Sampling)"]
    
    J2["<50% Suppression"]
    K2["Ectopic ACTH Syndrome"]
    L2["CECT Chest / Abdomen"]
    M2["68Ga-DOTATATE PET CT Scan"]

    %% Flow / Connections
    A --> B
    B --> Screening
    Screening --> D
    D --> E
    
    %% Independent Pathway
    E --> F1
    F1 --> G1
    G1 --> H1
    H1 --> I1
    H1 --> I2
    
    %% Dependent Pathway
    E --> F2
    F2 --> G2
    G2 --> H2
    H2 -- "Yes" --> J1
    H2 -- "No" --> J2
    
    J1 --> K1
    K1 --> L1
    L1 --> M1
    
    J2 --> K2
    K2 --> L2
    L2 --> M2

    %% Design Themes and Styles
    classDef mainNode fill:#fffdf0,stroke:#d4af37,stroke-width:2px;
    classDef phase fill:#f0f5ff,stroke:#3385ff,stroke-width:1.5px;
    classDef independent fill:#fff5f5,stroke:#ff3333,stroke-width:1.5px;
    classDef dependent fill:#f3fcf3,stroke:#28a745,stroke-width:1.5px;
    
    class A,B,D,E mainNode;
    class C1,C2,C3 phase;
    class F1,G1,H1,I1,I2 independent;
    class F2,G2,H2,J1,K1,L1,M1,J2,K2,L2,M2 dependent;

    %% Branch Arrow Tuning
    linkStyle 4 stroke:#ff3333,stroke-width:2px;
    linkStyle 9 stroke:#28a745,stroke-width:2px;
```

### Step 1: Confirmation of Endogenous Hypercortisolism
_Per the 2008 Endocrine Society Clinical Practice Guidelines, at least **two concordant abnormal screening tests** are required to establish the diagnosis of Cushing syndrome._ Exogenous glucocorticoid exposure must be strictly excluded prior to testing.
#### 1. 24-Hour Urinary Free Cortisol (UFC)
- **Principle:** Measures unbound, biologically active circulating cortisol filtered into urine over a 24-hour period.
- **Diagnostic Cutoff:** $UFC >3\times$ the upper limit of normal ($>50\text{ }\mu\text{g/day}$ or $>1380\text{ nmol/day}$) confirms hypercortisolism. High diagnostic sensitivity ($>90\%$).
- **Special Considerations:** Requires accurate collection and normal renal function (GFR $>30\text{ mL/min}$). First-line choice in pregnancy.
#### 2. 1 mg Overnight Dexamethasone Suppression Test (ONDST)
- **Principle:** Dexamethasone (potent synthetic glucocorticoid) is administered at $11\text{ PM}$ ($23:00\text{ h}$) to suppress pituitary ACTH secretion via feedback; serum cortisol is measured at $8\text{ AM}$ the following morning.
- **Diagnostic Cutoff:** Normal baseline response suppresses $8\text{ AM}$ serum cortisol to $\le 1.8\text{ }\mu\text{g/dL}$ ($\le 50\text{ nmol/L}$). Post-dexamethasone cortisol $>1.8\text{ }\mu\text{g/dL}$ indicates loss of physiological feedback inhibition.
- **Interference:** False positives occur with $CYP3A4$ enzyme inducers (e.g., phenytoin, carbamazepine, rifampin) which accelerate dexamethasone clearance, or conditions that elevate Cortisol-Binding Globulin (CBG) such as high-dose estrogen therapy or oral contraceptive pills (stop OCPs for 6 weeks prior to testing).
#### 3. Late-Night Salivary Cortisol
- **Principle:** Measures unbound free serum cortisol in saliva at $11\text{ PM} - 12\text{ Midnight}$, evaluating loss of normal circadian diurnal variability (cortisol normally reaches its physiological nadir at midnight).
- **Diagnostic Cutoff:** Late-night salivary cortisol $>145\text{ ng/dL}$ ($>4\text{ nmol/L}$ or $>5.5\text{ nmol/L}$) on two separate nights is diagnostic.
#### 4. Low-Dose Dexamethasone Suppression Test (LDDST)
- **Protocol:** Dexamethasone $0.5\text{ mg}$ orally every 6 hours for 48 hours ($2.0\text{ mg}$ total daily dose over 2 days).
- **Diagnostic Cutoff:** Failure to suppress serum cortisol to $<1.8\text{ }\mu\text{g/dL}$ ($<50\text{ nmol/L}$) at 48 hours confirms hypercortisolism. Preferred test for patients with pseudo-Cushing states.

### Step 2: Differentiating ACTH-Dependent from ACTH-Independent Causes
Once hypercortisolism is established, baseline morning **plasma ACTH** is measured to categorize the pathophysiology:
- **Plasma ACTH $<10\text{ pg/mL}$ ($<2.2\text{ pmol/L}$):** Indicates **ACTH-Independent Cushing Syndrome**. High cortisol from an autonomous adrenal adenoma, carcinoma, or nodular hyperplasia suppresses pituitary ACTH. Next step: **Non-contrast CECT or MRI of the Adrenal Glands**.
- **Plasma ACTH $>15-20\text{ pg/mL}$ ($>3.3\text{ pmol/L}$):** Indicates **ACTH-Dependent Cushing Syndrome**. Elevated cortisol is driven by excess ACTH from a pituitary corticotroph adenoma or an ectopic tumor. Next step: Proceed to dynamic tests to differentiate Pituitary vs. Ectopic ACTH sources.
### Step 3: Differentiating Cushing Disease (Pituitary) from Ectopic ACTH Syndrome
#### 1. High-Dose Dexamethasone Suppression Test (HDDST)
- **Protocol:** Dexamethasone $2\text{ mg}$ orally every 6 hours for 48 hours ($8\text{ mg}$ total/day) or a single $8\text{ mg}$ oral dose given at midnight.
- **Interpretation:**
    - **$\ge 50%$ Suppression** of baseline serum or urinary cortisol: Confirms **Cushing Disease** (Pituitary corticotroph adenomas retain partial receptor responsiveness to high-dose glucocorticoid feedback).
    - **$<50%$ Suppression:** Indicates **Ectopic ACTH Syndrome** or Adrenal Tumors (Ectopic non-endocrine tumors lack negative feedback sensitivity).
#### 2. Corticotropin-Releasing Hormone (CRH) Stimulation Test
- **Protocol:** Ovine CRH^[Ovine CRH (corticorelin ovine triflutate, or oCRH) is ==a synthetic 41-amino-acid peptide analog of natural sheep corticotropin-releasing hormone==] ($1\text{ }\mu\text{g/kg}$ or $100\text{ }\mu\text{g}$ IV) is administered.
- **Interpretation:**
    - **$\uparrow$ ACTH by $>40\%$** and **$\uparrow$ Cortisol by $>20\%$** above baseline at $15-30\text{ minutes}$: Confirms **Cushing Disease**.
    - **No significant response:** Indicates **Ectopic ACTH Syndrome**.
#### 3. Bilateral Inferior Petrosal Sinus Sampling (BIPSS) — Gold Standard #pgmedicine 
- **Indications:** Indicated in ACTH-dependent Cushing syndrome when pituitary MRI is negative, non-diagnostic, or reveals a lesion $<6\text{ mm}$.
- **Procedure:** Microcatheters are placed into both right and left inferior petrosal sinuses (draining the pituitary) and a peripheral vein; ACTH levels are sampled simultaneously at baseline and $2-10\text{ minutes}$ following IV CRH injection.
- **Diagnostic Cutoff:**
    - **Petrosal-to-Peripheral ACTH Ratio $>2.0$** (unstimulated/baseline) OR **$>3.0$** (post-CRH stimulation): Diagnostic of **Cushing Disease (Pituitary Source)**.
    - **Petrosal-to-Peripheral ACTH Ratio $<1.4 - 1.7$:** Confirms **Ectopic ACTH Syndrome**.
### Step 4: Radiological Imaging & Tumor Localization
- **Pituitary Disease:** Thin-cut Gadolinium-enhanced Pituitary MRI. Corticotroph microadenomas present as hypoenhancing sellar lesions on T1-weighted sequences.
- **Adrenal Disease:** Unenhanced CECT or MRI of the adrenals.
    - Adenomas are typically small ($<3-4\text{ cm}$), homogeneous, smooth, lipid-rich ($<10\text{ Hounsfield Units}$ on unenhanced CT), with high contrast washout ($>60\%$).
    - Adrenocortical Carcinomas are typically large ($>5\text{ cm}$), irregular, heterogeneous, with central necrosis, calcification, low lipid content ($>10\text{ HU}$), and vascular invasion.
- **Ectopic ACTH Disease:** Fine-cut CECT of Chest, Abdomen, and Pelvis (for small cell lung cancer, carcinoids). Functional imaging with **${}^{68}\text{Ga-DOTATATE}$ PET-CT** or Octreotide scintigraphy ($\text{SSTR}_2$ receptor targeting).

| Diagnostic Parameter     | Cushing Disease              | Ectopic ACTH Syndrome          | Adrenal Adenoma                 | Adrenal Carcinoma               |
| :----------------------- | :--------------------------- | :----------------------------- | :------------------------------ | :------------------------------ |
| **Baseline 24h UFC**     | Elevated ($>3\times$ ULN)    | Severely Elevated              | Elevated                        | Severely Elevated               |
| **1 mg ONDST Cortisol**  | $>1.8\text{ }\mu\text{g/dL}$ | $>1.8\text{ }\mu\text{g/dL}$   | $>1.8\text{ }\mu\text{g/dL}$    | $>1.8\text{ }\mu\text{g/dL}$    |
| **Baseline Plasma ACTH** | Normal / Mildly High         | High ($>100-300\text{ pg/mL}$) | Suppressed ($<10\text{ pg/mL}$) | Suppressed ($<10\text{ pg/mL}$) |
| **HDDST Suppression**    | $\ge 50\%$ Suppression       | No Suppression                 | No Suppression                  | No Suppression                  |
|**BIPSS Ratio (Post-CRH)**|$>3.0$|$<1.4 - 1.7$|Not Indicated|Not Indicated|
|**Adrenal Morphology**|Bilateral Hyperplasia|Bilateral Hyperplasia|Unilateral Mass ($<4\text{ cm}$)|Large Mass ($>5\text{ cm}$)|

---

## Medical & Surgical Management
The management goals in Cushing syndrome are to normalize systemic cortisol levels, eliminate tumor mass effects, reverse clinical comorbidities, and prevent disease recurrence.

```mermaid
flowchart TD
    %% Node Definitions
    A([Cushing Syndrome Management])

    %% Primary Arms
    B["<b>Cushing Disease</b>"]
    C["<b>Adrenal Neoplasm</b>"]
    D["<b>Ectopic ACTH</b>"]

    %% Primary Interventions
    B1["Transsphenoidal<br>Hypophysectomy"]
    C1["Laparoscopic / Open<br>Adrenalectomy"]
    D1["Surgical Resection<br>of Ectopic Tumor"]

    %% Complications / Secondary Arms
    B2["<b>Failed / Relapse</b><br><br>• Reoperation<br>• Pasireotide<br>• Ketoconazole<br>• Metyrapone<br>• Radiotherapy<br>• Bilateral Adrenalectomy"]
    C2["<b>Post-Op Care</b><br><br>• Glucocorticoid<br>  Replacement"]
    D2["<b>Unresectable / Occult Tumor</b><br><br>• Medical Blockade:<br>  - Metyrapone<br>  - Ketoconazole<br>  - Etomidate"]

    %% Flow / Connections
    A --> B
    A --> C
    A --> D

    B --> B1
    B1 --> B2

    C --> C1
    C1 --> C2

    D --> D1
    D1 --> D2

    %% Styling & Design
    classDef main fill:#fffdf0,stroke:#d4af37,stroke-width:2px;
    classDef cd fill:#f0f5ff,stroke:#3385ff,stroke-width:1.5px;
    classDef adrenal fill:#fff5f5,stroke:#ff3333,stroke-width:1.5px;
    classDef ectopic fill:#f3fcf3,stroke:#28a745,stroke-width:1.5px;

    class A main;
    class B,B1,B2 cd;
    class C,C1,C2 adrenal;
    class D,D1,D2 ectopic;
```

### Surgical Interventions (Primary Treatment of Choice)
- **Cushing Disease:** **Transsphenoidal Hypophysectomy (TSH)** via an endoscopic or microscopic selective adenomectomy. Immediate surgical cure rate is $70-90\%$ for microadenomas. Postoperatively, patients experience transient HPA axis suppression and require low-dose hydrocortisone replacement for up to $6-12\text{ months}$ until endogenous HPA recovery.
- **Adrenal Adenoma:** **Laparoscopic Unilateral Adrenalectomy**. Cure rate approaches $100\%$. Contralateral adrenal cortical atrophy mandates perioperative and postoperative hydrocortisone cover until the remaining gland recovers.
- **Adrenocortical Carcinoma:** **Open Exploratory Laparotomy & Radical Adrenalectomy** with en-bloc regional lymph node dissection. High recurrence rates; requires adjuvant therapy.
- **Bilateral Adrenalectomy:** Indicated as second-line definitive therapy for refractory Cushing disease failing surgery/radiotherapy, or in occult/unresectable ectopic ACTH syndrome.

### Post-Adrenalectomy Complication: Nelson Syndrome
- **Definition:** Development or rapid expansion of an aggressive ACTH-secreting pituitary macroadenoma following bilateral adrenalectomy in patients with Cushing disease.
- **Pathophysiology:** Complete removal of adrenal cortisol eliminates negative feedback on the pre-existing pituitary corticotroph microadenoma, leading to uncontrolled adenomatous proliferation.
- **Clinical Presentation:** High-grade hyperpigmentation (extreme plasma ACTH and $\beta$-LPH levels) and local sellar mass effect features (bitemporal hemianopia, headache, cranial nerve III, IV, VI palsies).
- **Prevention & Treatment:** Prophylactic pituitary radiotherapy following adrenalectomy; surgical transsphenoidal debulking or stereotactic radiosurgery for established cases.

### Medical Pharmacotherapy (Steroidogenesis Inhibitors & Receptor Blockers)
![Steroidogenesis](https://resources.ama.uk.com/glowm_www/graphics/figures/v5/0010/005f.jpg)
Used for preoperative preparation to reduce surgical risk, in patients awaiting radiation effects, or in unresectable/metastatic disease.
#### 1. Adrenal Steroidogenesis Inhibitors
- **Metyrapone:** Selective competitive inhibitor of $11\beta$-Hydroxysteroid Dehydrogenase ($CYP11B1$), blocking the final step of cortisol synthesis ($11\text{-deoxycortisol} \rightarrow \text{cortisol}$). Upstream accumulation of $11\text{-deoxycorticosterone}$ and adrenal androgens may cause hypertension, hypokalemia, and hirsutism. **Drug of choice for hypercortisolism during pregnancy**. #pgmedicine 
- **Ketoconazole:** Antifungal imidazole derivative that strongly inhibits $CYP17A1$ ($17\alpha\text{-hydroxylase/17,20-lyase}$) and $CYP11A1$ (cholesterol side-chain cleavage). Potent and highly effective; major adverse effects include **hepatotoxicity** (monitor LFTs), gastrointestinal distress, and gynecomastia/hypogonadism in males due to antiandrogenic activity. (_Levoketoconazole_ is a purified enantiomer with higher potency).
- **Osilodrostat:** Potent oral nonsteroidal $11\beta$-hydroxylase ($CYP11B1$) and $CYP11B2$ inhibitor approved for Cushing disease. Highly effective at normalizing UFC ($86\%$ response rate). Side effects: adrenal insufficiency, QTc prolongation, hypokalemia.
- **Etomidate:** Anesthetic imidazole agent that inhibits $CYP11B1$ at subhypnotic doses. Administered as a continuous low-dose IV infusion ($0.03\text{ mg/kg}$ bolus followed by $0.1-0.3\text{ mg/kg/h}$) for rapid emergency control in acute **"Cushing Crisis"** (severe psychosis, malignant hypertension, severe hypokalemic sepsis).
- **Mitotane ($o,p'\text{-DDD}$):** Synthetic adrenolytic drug structurally related to the insecticide DDT. Induces selective necrosis of adrenocortical cells and inhibits $CYP11A1$. Used as adjuvant therapy following resection of **Adrenocortical Carcinoma**.
#### 2. Pituitary-Directed Medical Agents
- **Pasireotide:** Multireceptor somatostatin receptor ligand (SSRL) with highest binding affinity for $\text{SSTR}_5$ overexpressed on corticotroph adenomas. Inhibits ACTH secretion. Major adverse effect: **severe hyperglycemia / new-onset diabetes** due to concurrent inhibition of pancreatic insulin and incretin secretion.
- **Cabergoline:** High-affinity Dopamine $D_2$ receptor agonist. Inhibits ACTH release in $30\%$ of corticotroph adenomas expressing $D_2$ receptors.
#### 3. Glucocorticoid Receptor Antagonist
- **Mifepristone (RU-486):** Non-selective Glucocorticoid Receptor ($GR$) and Progesterone Receptor antagonist. Directly blocks peripheral cortisol action without lowering cortisol levels (ACTH and cortisol levels remain elevated due to loss of negative feedback). Indicated for controlling severe hyperglycemia in Cushing syndrome with type 2 diabetes.

|Drug Class|Drug Name|Mechanism of Action|Main Clinical Indications|Key Adverse Effects|
|:--|:--|:--|:--|:--|
|**Steroidogenesis Inhibitor**|**Metyrapone**|Inhibits $11\beta$-hydroxylase ($CYP11B1$)|Pre-op control, Cushing Disease, **Safe in Pregnancy**|Hirsutism, hypertension, hypokalemia, nausea|
|**Steroidogenesis Inhibitor**|**Ketoconazole**|Inhibits $CYP17A1$ & $CYP11A1$|Medical management of Cushing syndrome|**Hepatotoxicity**, gynecomastia, hypogonadism|
|**Steroidogenesis Inhibitor**|**Osilodrostat**|Potent $CYP11B1$ / $CYP11B2$ inhibitor|Persistent/recurrent Cushing Disease|Adrenal insufficiency, QTc prolongation, fatigue|
|**IV Adrenal Inhibitor**|**Etomidate**|Subhypnotic $CYP11B1$ blockade|Emergency **"Cushing Crisis"** (IV infusion)|Sedation, adrenal insufficiency, myoclonus|
|**Adrenolytic Agent**|**Mitotane**|Adrenocortical cytolysis & $CYP11A1$ block|Adrenocortical Carcinoma (Adjuvant)|Anorexia, nausea, ataxia, lethargy, hypercholesterolemia|
|**Pituitary SSRL**|**Pasireotide**|Agonist at $\text{SSTR}_5$ receptors|Recurrent/unresectable Cushing Disease|**Severe Hyperglycemia / Diabetes**, cholelithiasis|
|**GR Antagonist**|**Mifepristone**|Competitive $GR$ & PR antagonist|Hyperglycemia secondary to Cushing syndrome|Hypokalemia, hypertension, endometrial hyperplasia|

---
## High-Yield Exam Summary Pearls #pgmedicine 
- **Most Common Cause Overall:** Exogenous (iatrogenic) corticosteroid administration.
- **Most Common Endogenous Cause:** Cushing Disease (Pituitary ACTH-secreting microadenoma, $70-75\%$).
- **Ectopic ACTH Classic Triad:** Severe hypokalemic metabolic alkalosis + marked hyperpigmentation + rapid-onset muscle wasting (most common cause: Small Cell Lung Carcinoma).
- **Most Discriminatory Screening Test:** 24-hour Urinary Free Cortisol ($>3\times$ ULN) or 1 mg Overnight Dexamethasone Suppression Test ($8\text{ AM Cortisol} >1.8\text{ }\mu\text{g/dL}$).
- **Gold Standard Diagnostic Test for ACTH Source:** Bilateral Inferior Petrosal Sinus Sampling (BIPSS) with post-CRH ratio $>3.0$ indicating Cushing disease.
- **Pathognomonic Pituitary Histology:** **Crooke Hyaline Change** (homogenous, lightly basophilic deposition of intermediate cytokeratin filaments in non-adenomatous anterior pituitary corticotrophs due to elevated cortisol exposure).
- **Surgical Treatment of Choice for Cushing Disease:** Transsphenoidal Hypophysectomy.
- **Key Post-Bilateral Adrenalectomy Complication:** **Nelson Syndrome** (Hyperpigmentation + aggressive enlargement of pituitary macroadenoma).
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
