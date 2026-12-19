---
status: pending
tags: []
subject: General Medicine
topic: Endocrine
up: 1
---
# Hypopituitarism

Hypopituitarism is a clinical condition characterized by the partial or complete deficiency of one or more anterior and/or posterior pituitary hormones. When all anterior pituitary hormonal axes are deficient, the condition is termed **panhypopituitarism**.

>[!Warning] Diagram alert: 
>Flowchart of hypothalamic pituitary thyroid adrenal gonadal axis and feedback loops in hypopituitarism
```mermaid
graph TD
    subgraph HYPO["Hypothalamus (Releasing Factors)"]
        TRH["TRH (Thyrotropin-Releasing Hormone)"]
        CRH["CRH (Corticotropin-Releasing Hormone)"]
        GnRH["GnRH (Gonadotropin-Releasing Hormone)"]
    end

    subgraph PIT["Anterior Pituitary (Hypopituitarism)"]
        PIT_FAIL["Pituitary Dysfunction / Pathology<br/>(e.g., Adenoma, Sheehan Syndrome, Apoplexy, Trauma)"]
        TSH["↓ TSH (Thyroid-Stimulating Hormone)"]
        ACTH["↓ ACTH (Adrenocorticotropic Hormone)"]
        LH_FSH["↓ LH & FSH (Gonadotropins)"]
    end

    subgraph GLANDS["Target Endocrine Glands"]
        THYROID["Thyroid Gland"]
        ADRENAL["Adrenal Cortex<br/>(Zona Fasciculata & Reticularis)"]
        GONADS["Gonads<br/>(Testes / Ovaries)"]
    end

    subgraph HORMONES["Target Hormones & Clinical Manifestations"]
        T3_T4["↓ Free T3 & T4<br/>(Secondary Hypothyroidism)"]
        CORTISOL["↓ Cortisol & DHEA<br/>(Secondary Adrenal Insufficiency)"]
        SEX_STEROIDS["↓ Testosterone / Estradiol & Progesterone<br/>(Hypogonadotropic Hypogonadism)"]
    end

    %% Releasing Factor Pathways
    TRH -->|Stimulates| PIT_FAIL
    CRH -->|Stimulates| PIT_FAIL
    GnRH -->|Stimulates| PIT_FAIL

    %% Impaired Pituitary Hormone Secretion
    PIT_FAIL -.->|Deficient Release| TSH
    PIT_FAIL -.->|Deficient Release| ACTH
    PIT_FAIL -.->|Deficient Release| LH_FSH

    %% Inadequate Tropic Stimulation
    TSH -->|Subnormal Stimulation| THYROID
    ACTH -->|Subnormal Stimulation| ADRENAL
    LH_FSH -->|Subnormal Stimulation| GONADS

    %% Hormone Secretion Failure
    THYROID -->|Decreased Synthesis| T3_T4
    ADRENAL -->|Decreased Synthesis| CORTISOL
    GONADS -->|Decreased Synthesis| SEX_STEROIDS

    %% Feedback Loops in Hypopituitarism
    T3_T4 -.->|Loss of Negative Feedback| TRH
    CORTISOL -.->|Loss of Negative Feedback| CRH
    SEX_STEROIDS -.->|Loss of Negative Feedback| GnRH

    T3_T4 -.->|"Incomplete Feedback Response (Pituitary Unresponsive)"| PIT_FAIL
    CORTISOL -.->|"Incomplete Feedback Response (Pituitary Unresponsive)"| PIT_FAIL
    SEX_STEROIDS -.->|"Incomplete Feedback Response (Pituitary Unresponsive)"| PIT_FAIL

    %% Styling
    style HYPO fill:#E3F2FD,stroke:#1565C0,stroke-width:2px
    style PIT fill:#FFECB3,stroke:#E65100,stroke-width:2px
    style GLANDS fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px
    style HORMONES fill:#F3E5F5,stroke:#6A1B9A,stroke-width:2px
```
---

## Etiology and Pathophysiology

Hypopituitarism results from diseases affecting either the pituitary gland directly (_primary hypopituitarism_) or the suprasellar hypothalamic structures and pituitary stalk (_secondary/tertiary hypopituitarism_).

>[!Warning] Diagram alert: 
>Etiological classification of primary and secondary hypopituitarism
```mermaid
graph LR
    Root["Classification of Hypopituitarism"]

    %% Branch 1: Anatomical / Pathophysiological Classification
    Root --> Site["1. By Anatomical / Pathophysiological Level"]
    
    Site --> Primary["Primary Hypopituitarism (Direct Pituitary Gland Involvement)"]
    Site --> Secondary["Secondary / Tertiary Hypopituitarism (Hypothalamic / Pituitary Stalk Involvement)"]

    %% Primary Causes
    Primary --> PrimCong["Congenital / Developmental"]
    PrimCong --> PrimGene["Genetic Mutations (PROP1, PIT1, TPIT)"]
    PrimCong --> PrimApla["Pituitary Aplasia / Dysplasia"]

    Primary --> PrimAcq["Acquired"]
    PrimAcq --> PrimNeop["Pituitary Tumors / Adenomas"]
    PrimAcq --> PrimVasc["Vascular / Ischemic (Sheehan Syndrome, Pituitary Apoplexy, Snake Bite)"]
    PrimAcq --> PrimIat["Iatrogenic / Trauma (Neurosurgery, Radiotherapy, Head Injury)"]
    PrimAcq --> PrimAuto["Autoimmune / Inflammatory (Lymphocytic Hypophysitis, Checkpoint Inhibitors)"]
    PrimAcq --> PrimInf["Infectious / Infiltrative (Pituitary Abscess, Hemochromatosis)"]

    %% Secondary / Tertiary Causes
    Secondary --> SecCong["Congenital / Developmental"]
    SecCong --> SecKall["Kallmann Syndrome (Isolated GnRH Deficiency + Anosmia)"]
    SecCong --> SecMid["Midline Anatomical Defects / Septo-Optic Dysplasia"]
    SecCong --> SecPrad["Syndromic (Prader-Willi, Bardet-Biedl)"]

    Secondary --> SecAcq["Acquired"]
    SecAcq --> SecStalk["Pituitary Stalk Disruption / Compression"]
    SecAcq --> SecTum["Hypothalamic / Suprasellar Masses (Craniopharyngioma, Meningioma, Glioma)"]
    SecAcq --> SecInf["Infiltrative / Granulomatous (Sarcoidosis, Histiocytosis X / LCH)"]
    SecAcq --> SecInfec["CNS Infections (Meningitis, Encephalitis, Tuberculosis)"]
    SecAcq --> SecFunc["Functional / Reversible (Anorexia Nervosa, Severe Stress, Chronic Illness, Extreme Exercise)"]

    %% Branch 2: Extent of Hormonal Loss
    Root --> Extent["2. By Extent of Hormonal Deficit"]
    Extent --> Panhypo["Panhypopituitarism (Complete / Multiple Pituitary Hormone Loss)"]
    Extent --> PartialHypo["Partial / Isolated Pituitary Hormone Deficiency"]

    PartialHypo --> IsoGH["Isolated Growth Hormone Deficiency"]
    PartialHypo --> IsoGonad["Isolated Gonadotropin Deficiency (LH / FSH)"]
    PartialHypo --> IsoACTH["Isolated ACTH Deficiency"]
    PartialHypo --> IsoTSH["Isolated TSH Deficiency"]
```
### 1. Neoplastic and Mass Lesions (Most Common)
- **Pituitary Adenomas**: Macroadenomas (>10 mm) cause tissue destruction and mechanical compression of normal pituitary parenchyma or stalk.
- **Craniopharyngiomas**: Benign suprasellar cystic tumors arising from remnants of Rathke's pouch; represent the **most common cause of hypopituitarism in children**.
*  **Pituitary apoplexy:** Refers to sudden bleeding (haemorrhage) into a pituitary adenoma, leading to rapid destruction of the glandular tissue. 
- **Other Sellar/Parasellar Mass Lesions**: Meningiomas, Rathke's cleft cysts, optic gliomas, chordomas, and metastatic carcinomas (e.g., breast, lung, renal cell).

### 2. Vascular Disorders
- **Sheehan's Syndrome**: Ischemic necrosis of the anterior pituitary gland following massive postpartum hemorrhage (PPH) and severe hypovolemic shock. During pregnancy, the hyperplastic pituitary gland doubles in size without a proportional increase in blood supply, rendering it extremely vulnerable to ischemic infarction.
   *   *Pathogenesis:* During pregnancy, the pituitary gland normally doubles in size, but its blood supply does not increase proportionally. If the patient experiences hypotensive shock (e.g., from excessive haemorrhage) or disseminated intravascular coagulation ([[Disseminated Intravascular Coagulopathy|DIC]]) during or following delivery, it precipitates ischaemic necrosis of the enlarged pituitary. 
    *   Patients with long-standing [[diabetes mellitus]] appear to be at an increased risk of developing this complication.
- **Pituitary Apoplexy**: Acute fulminant hemorrhage or infarction into a preexisting pituitary adenoma, presenting as a sudden neuroendocrine emergency.
- **Vascular Insults**: Internal carotid artery aneurysms, severe hypotension, and viper bite envenomation.

### 3. Inflammatory, Infiltrative, and Infectious Disorders
- **Lymphocytic Hypophysitis**: Autoimmune T-cell-mediated inflammation of the pituitary gland, characteristically occurring in late pregnancy or the early postpartum period, or induced by immune checkpoint inhibitor cancer immunotherapies (e.g., ipilimumab, pembrolizumab).
- **Infiltrative Granulomatous Diseases**: Sarcoidosis, Langerhans cell histiocytosis (Histiocytosis X), and Hemochromatosis (iron overload).
- **Infections**: Tuberculosis, syphilis, fungal infections, toxoplasmosis, and HIV-associated infections.

### 4. Traumatic and Iatrogenic Causes

- **Traumatic Brain Injury (TBI)**: Head trauma from motor vehicle accidents or contact sports.
- **Iatrogenic Injury**: Sellar/parasellar neurosurgery or whole-brain/cranial radiotherapy.

### 5. Genetic and Developmental Abnormalities

- **Transcription Factor Mutations**: Inherited mutations in _PROP-1_ (most common genetic cause), _PIT-1_ (_POU1F1_), _HESX1_, _TPIT_, _LHX3_, _LHX4_, _GATA3_, and _DAX1_.
- **Congenital Midline Defects**: Septo-optic dysplasia, holoprosencephaly, and pituitary agenesis/hypoplasia.
- **Kallmann Syndrome**: Isolated GnRH deficiency combined with anosmia/hyposmia due to defective neural migration (_KAL1_, _FGFR1_ mutations).

### 6. Structural & Functional Disorders

- **Empty Sella Syndrome**: Herniation of the subarachnoid space into the sella turcica through an incomplete diaphragma sellae, leading to CSF pressure-induced atrophy of the pituitary gland.
- **Functional Suppression**: Severe systemic illness, starvation, anorexia nervosa, emotional deprivation (psychosocial dwarfism), or extreme exercise.

---

## Sequential Pattern of Hormone Loss

In progressive pituitary damage, hormonal secretion fails in a characteristic, predictable sequence:

> **Mnemonic for Order of Hormone Loss:** "**G**reat **L**eaders **T**rust **A**ll"
> 
> - **G**: Growth Hormone (GH) – _First to be lost_
> - **L**: LH & FSH (Gonadotropins) – _Second to be lost_
> - **T**: Thyroid-Stimulating Hormone (TSH) – _Third to be lost_
> - **A**: Adrenocorticotropic Hormone (ACTH) – _Last anterior hormone lost_ _(Note: Prolactin deficiency occurs primarily in postpartum pituitary necrosis/Sheehan's syndrome, while ADH deficiency signifies primary hypothalamic or stalk disruption)_.

while medications are given, first steroid drugs are used to replace ACTH, or else an adrenal crisis will develop
>[!Warning] Diagram alert: 
>Sequential pattern of pituitary hormone loss in progressive hypopituitarism

---

## Clinical Features
Clinical manifestations depend on whether the deficiency is single or multiple, the age of onset (pediatric vs. adult), and the underlying cause.

### 1. Growth Hormone (GH) Deficiency
- **Pediatric Presentation**:
    - Severe growth failure and proportionate short stature.
    - Retarded bone age relative to chronological age.
    - Immature "cherubic" round facies with prominent forehead, depressed nasal bridge, and delayed dental eruption.
    - Central adiposity, micropenis, and neonatal hypoglycemic seizures (especially when combined with ACTH deficiency).
    - _Lorain Syndrome_: Pure growth failure with normal body proportions.
    - _Fröhlich Syndrome_: Delayed skeletal maturation associated with adiposity, hypogonadism, and slipped proximal femoral/tibial epiphyses.
- **Adult Presentation**:
    - Decreased lean muscle mass and reduced exercise capacity.
    - Increased visceral/truncal adiposity and high waist-to-hip ratio.
    - Hyperlipidemia, premature atherosclerosis, and increased cardiovascular mortality.
    - Reduced bone mineral density resulting in premature osteopenia and osteoporosis.
    - Fine wrinkling of the skin, psychological depression, and social isolation.

### 2. Gonadotropin (LH and FSH) Deficiency

- **Females**:
    - _Prepubertal_: Delayed puberty and primary amenorrhea.
    - _Postpubertal_: Oligomenorrhea or secondary amenorrhea, loss of libido, dyspareunia, vaginal dryness, hot flashes, breast atrophy, and premature osteoporosis.
- **Males**:
    - _Prepubertal_: Micropenis, cryptorchidism, and delayed puberty.
    - _Postpubertal_: Loss of libido, erectile dysfunction, decreased muscle mass, reduced shaving frequency, soft/atrophic testes, gynaecomastia, and azoospermia/infertility.

### 3. TSH Deficiency (Secondary Hypothyroidism)
- Manifests with tiredness, lethargy, cold intolerance, constipation, bradycardia, dry skin, fatigue, and weight gain.
- **Distinction from Primary Hypothyroidism**: Secondary hypothyroidism is generally milder; classic myxedema, gross periorbital edema, and goiter are **absent**.

### 4. ACTH Deficiency (Secondary Adrenal Insufficiency)
- Fatigue, severe weakness, weight loss, anorexia, nausea, vomiting, postural hypotension, and fasting hypoglycemia.
- **CRITICAL Diagnostic Distinctions from Primary Adrenal Insufficiency (Addison's Disease)**:
    1. **No Hyperpigmentation**: Patients exhibit striking **alabaster-like skin pallor** due to the absence of ACTH and $\beta$-lipotropin ($\beta$-LPH) stimulation of melanocytes.
    2. **No Mineralocorticoid Deficiency**: Aldosterone secretion by the zona glomerulosa is maintained by the renin-angiotensin-aldosterone system (RAAS); therefore, **serum potassium ($K^+$) is completely normal**, and hyperkalemia does NOT occur. Hyponatremia is dilutional due to impaired free-water clearance.

### 5. Prolactin Deficiency
- Isolated inability to lactate in the postpartum period (**lactational failure**); hallmark early feature of Sheehan's syndrome.

### 6. Local Mass Effects (Sellar Expansion)
- **Headache**: Due to stretching of the diaphragma sellae.
- **Visual Field Defects**: Compression of the optic chiasm causing **bitemporal hemianopia** (upper outer quadrantanopia initially).
- **Cranial Nerve Palsies**: Lateral invasion into the cavernous sinus causing cranial nerve III, IV, and VI palsies (diplopia, ptosis, facial numbness).

---

## Diagnostic Evaluation
Diagnosis requires demonstrating low target organ hormone concentrations in the presence of low or inappropriately normal pituitary trophic hormones, followed by neuroimaging.

>[!Warning] Diagram alert: 
>Diagnostic algorithm for suspected hypopituitarism
```mermaid
flowchart TD
    A["Clinical Suspicion of Hypopituitarism<br/>(Symptoms of Target Gland Deficits or Mass Effects)"] --> B["Baseline Initial Hormonal Evaluation"]

    subgraph Evaluation ["Axis-Specific Initial Evaluation"]
        B --> C["Adrenal Axis: 8 AM Serum Cortisol"]
        B --> D["Thyroid Axis: Free T4 & Serum TSH"]
        B --> E["Gonadal Axis: LH, FSH & Testosterone (Males) or Estradiol/Menses (Females)"]
        B --> F["Growth Hormone Axis: Serum IGF-1"]
        B --> G["Prolactin Axis: Baseline Serum Prolactin"]
        B --> H["Posterior Pituitary (if Polyuria/Polydipsia): Serum & Urine Osmolality"]
    end

    C --> C1{"8 AM Cortisol Level"}
    C1 -- "> 18 µg/dL (500 nmol/L)" --> C2["ACTH Axis Intact"]
    C1 -- "< 3-5 µg/dL (100-140 nmol/L)" --> C3["ACTH Deficiency Confirmed"]
    C1 -- "3 - 18 µg/dL (Indeterminate)" --> C4["Perform Dynamic Test (ITT / Cosyntropin / Metyrapone)"]
    C4 -- "Peak Cortisol < 18 µg/dL" --> C3
    C4 -- "Peak Cortisol > 18 µg/dL" --> C2

    D --> D1{"Free T4 & TSH Results"}
    D1 -- "Low Free T4 + Low/Inappropriately Normal TSH" --> D2["Central Hypothyroidism Confirmed"]
    D1 -- "Normal Free T4 & TSH" --> D3["Thyroid Axis Intact"]

    E --> E1{"Sex Steroids & Gonadotropins"}
    E1 -- "Low Testosterone/Estradiol + Low/Normal LH & FSH" --> E2["Central Hypogonadism Confirmed"]
    E1 -- "Normal Values for Age/Sex" --> E3["Gonadal Axis Intact"]

    F --> F1{"IGF-1 Level & Clinical Suspicion"}
    F1 -- "Low IGF-1 or High Clinical Suspicion" --> F2["GH Provocative Test (ITT / Glucagon / Arginine+GHRH / Macimorelin)"]
    F2 -- "Subnormal Peak GH Response" --> F3["GH Deficiency Confirmed"]
    F2 -- "Normal Peak GH Response" --> F4["GH Axis Intact"]

    G --> G1{"Serum Prolactin Level"}
    G1 -- "Elevated Prolactin" --> G2["Hyperprolactinemia (Stalk Compression vs. Prolactinoma)"]
    G1 -- "Low Prolactin" --> G3["Lactotrope Deficiency"]

    H --> H1{"Serum/Urine Osmolality & Water Deprivation"}
    H1 -- "High Plasma Osmolality + Dilute Urine (Fails to Concentrate)" --> H2["Central Diabetes Insipidus Confirmed"]

    C3 --> I["Initiate Targeted Hormone Replacement<br/>(Replace Glucocorticoids BEFORE Thyroid Hormone)"]
    D2 --> I
    E2 --> I
    F3 --> I
    H2 --> I

    I --> J["Anatomic & Etiologic Evaluation: Pituitary MRI with Contrast"]
    J --> K["Formal Visual Field Perimetry (if Optic Chiasm Compression/Sellar Mass Present)"]
```
### 1. Basal Biochemical Testing

|Hormonal Axis|Target Organ Hormone|Pituitary Hormone|Interpretation in Hypopituitarism|
|:--|:--|:--|:--|
|**Adrenal Axis**|Morning Serum Cortisol|Plasma ACTH|Cortisol <5 $\mu$g/dL with low/normal ACTH confirms deficiency.|
|**Thyroid Axis**|Free $T_4$|Serum TSH|Low Free $T_4$ with low or inappropriately normal TSH.|
|**Gonadal Axis (Male)**|Fasting Morning Testosterone|Serum LH & FSH|Low Testosterone with low/normal LH and FSH.|
|**Gonadal Axis (Female)**|Serum Estradiol|Serum LH & FSH|Low Estradiol with low/normal LH and FSH.|
|**Growth Axis**|Serum IGF-1|Serum GH|Low IGF-1 for age/sex (Random GH is unhelpful due to pulsatility).|

### 2. Dynamic (Provocative) Testing

- **ACTH Reserve**:
    - _Insulin Tolerance Test (ITT)_: Gold standard. Regular insulin (0.05–0.15 U/kg IV) induces hypoglycemia (blood glucose <40 mg/dL). Normal response: peak cortisol >18–20 $\mu$g/dL. _Contraindicated in ischemic heart disease and epilepsy_.
    - _Short Cosyntropin^[Synthetic ACTH analogue, directly stimulates adrenal Glands] (Synacthen) Stimulation Test_: 250 $\mu$g IV/IM ACTH given. Subnormal cortisol response (<18 $\mu$g/dL at 30/60 min) indicates secondary adrenal atrophy.
- **GH Reserve**:
    - Confirmed by failure of peak GH to exceed 3–5 $\mu$g/L (adults) or 7–10 $\mu$g/L (children) following two stimulatory tests (e.g., Insulin-induced hypoglycemia, Arginine, Glucagon, or Clonidine).

### 3. Neuroimaging & Perimetry
- **Gadolinium-Enhanced Pituitary MRI**: Investigation of choice to visualize sellar/parasellar masses, stalk deviation, apoplexy, or an empty sella.
- **Formal Visual Field Perimetry**: Evaluates optic chiasm compression.

---

## Management and Hormone Replacement Therapy
Management requires treating the underlying cause (e.g., tumor resection) and providing lifelong physiological hormone replacement.

> **CRITICAL GOLDEN RULE OF REPLACEMENT:** **Glucocorticoid replacement MUST ALWAYS precede Levothyroxine ($T_4$) replacement!** _Reason_: Administering thyroid hormone increases hepatic metabolic clearance of cortisol and elevates basal metabolic rate. In a patient with uncorrected secondary adrenal insufficiency, this can instantly precipitate a life-threatening **acute adrenal crisis**!

### Detailed Replacement Regimens
>[!Warning] Diagram alert: 
>Hormone replacement strategy in panhypopituitarism showing mandatory drug sequencing
```mermaid
flowchart TD
    A["Diagnosis of Panhypopituitarism"] --> B["STEP 1: Glucocorticoid Replacement<br/>(MANDATORY FIRST STEP)<br/>*Must precede thyroid hormone therapy to avoid precipitating acute adrenal crisis*"]

    subgraph Axis1 ["1. Adrenal Axis"]
        B --> B1["• Hydrocortisone: 10–20 mg morning, 5–10 mg afternoon<br/>• OR Cortisone Acetate: 25 mg morning, 12.5 mg afternoon<br/>• OR Prednisone / Prednisolone: 5 mg morning"]
    end

    B1 --> C["STEP 2: Thyroid Hormone Replacement<br/>(Initiate ONLY AFTER cortisol replacement is established)"]

    subgraph Axis2 ["2. Thyroid Axis"]
        C --> C1["• Levothyroxine (L-T4): 50–150 µg (0.075–0.15 mg) PO daily<br/>*(Start low at 12.5–25 µg/day in elderly or IHD)*"]
    end

    C1 --> D["STEP 3: Sex Hormone Replacement<br/>(Initiate once Adrenal & Thyroid axes are clinically stable)"]

    subgraph Axis3 ["3. Gonadal Axis"]
        D --> D1{"Sex & Reproductive Goal"}

        D1 -- "Males (Hormone Replacement)" --> D2["• Testosterone Gel: 5–10 g/day applied topically<br/>• OR Testosterone Enanthate: 200 mg IM every 2 weeks"]
        D1 -- "Males (Fertility Desired)" --> D3["• hCG + hMG / recombinant FSH injections"]

        D1 -- "Females with Uterus" --> D4["• Conjugated Estrogen: 0.625–1.25 mg daily (Days 1–25)<br/>+ Progesterone / MPA: 5–10 mg daily (Days 16–25)"]
        D1 -- "Females without Uterus" --> D5["• Unopposed Conjugated Estrogen: 0.625–1.25 mg daily"]
        D1 -- "Females (Fertility Desired)" --> D6["• Pulsatile GnRH or Gonadotropins (hCG/hMG)"]
    end

    D2 --> E["STEP 4: Growth Hormone Replacement<br/>(If clinically indicated/symptomatic)"]
    D3 --> E
    D4 --> E
    D5 --> E
    D6 --> E

    subgraph Axis4 ["4. Somatotropic Axis"]
        E --> E1["• Adults: Somatropin 0.1–1.25 mg SC daily (titrated to IGF-1)<br/>• Children: Somatropin 0.02–0.05 mg/kg per day SC"]
    end

    E1 --> F["STEP 5: Posterior Pituitary Management<br/>(If central Diabetes Insipidus is present)"]

    subgraph Axis5 ["5. Posterior Pituitary"]
        F --> F1["• Desmopressin (DDAVP):<br/>  - Oral: 100–400 µg 2–3 times daily (or 0.1–0.8 mg PO daily)<br/>  - Nasal Spray: 5–20 µg 2–3 times daily<br/>  - SC/IV: 1–2 µg 1–2 times daily"]
    end
```

1. **Adrenocorticotropic Hormone (ACTH) Deficiency**:
    - **Glucocorticoid**: Hydrocortisone 10–20 mg upon waking and 5–10 mg in the late afternoon (mimicking physiological diurnal rhythm). Prednisone (5 mg daily) or Cortisone acetate are alternatives.
    - **Stress Rules**: Double or triple the oral dose during minor intercurrent infections or febrile illnesses. Administer IV Hydrocortisone 100 mg bolus followed by continuous infusion (200 mg/24 hours) during major surgery, trauma, or severe stress.
    - **Mineralocorticoid**: **NOT required** (aldosterone secretion remains intact).
2. **TSH Deficiency (Secondary Hypothyroidism)**:
    - **Levothyroxine ($T_4$)**: 50–150 $\mu$g orally once daily.
    - **Therapeutic Monitoring**: Dose adjustments MUST be guided by **Free $T_4$ levels** (aiming for the upper half of the normal reference range). **Serum TSH cannot be used** to monitor replacement adequacy because the pituitary is dysfunctional!
3. **Gonadotropin (LH/FSH) Deficiency**:
    - **Females (Infertility Not Desired)**: Cyclical estrogen and progestin therapy (e.g., conjugated equine estrogen 0.625–1.25 mg daily or transdermal estradiol patch + medroxyprogesterone 5–10 mg on days 16–25) or oral contraceptive pills.
    - **Males (Infertility Not Desired)**: Testosterone replacement via transdermal gel (50–100 mg daily), transdermal patch, or intramuscular depot injection (testosterone enanthate/cypionate 200 mg every 2 weeks).
    - **Induction of Fertility**: Exogenous gonadotropin therapy (hCG to mimic LH, combined with human menopausal gonadotropin or recombinant FSH to stimulate spermatogenesis/folliculogenesis) or pulsatile GnRH therapy via a subcutaneous pump.
4. **Growth Hormone (GH) Deficiency**:
    - **Pediatric**: Biosynthetic recombinant human Growth Hormone (somatotropin) 0.02–0.05 mg/kg per day subcutaneously.
    - **Adult**: Somatotropin 0.1–0.2 mg per day subcutaneously, titrated according to serum IGF-1 levels.
5. **Surgical & Targeted Therapies**:
    - Trans-sphenoidal hypophysectomy for resectable pituitary macroadenomas and sellar masses.
    - Dopamine agonists (Cabergoline or Bromocriptine) represent first-line medical therapy for prolactinomas.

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
