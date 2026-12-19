---
status: pending
tags: []
subject: General Medicine
topic: Renal
up: 23
Date: 2026-12-04
Time: 00:31
video link:
---
# Acute Kidney Injury (AKI)
**Acute Kidney Injury (AKI)** is defined as an abrupt decline in renal filtration and excretory function occurring over hours to days, leading to the accumulation of nitrogenous waste products (urea, creatinine) and the dysregulation of extracellular fluid volume, electrolytes, and acid-base homeostasis. AKI is a clinical and functional syndrome rather than a single structural disease entity.

---

### Diagnostic Criteria and Staging

Modern clinical nephrology categorizes AKI using standardized consensus systems, predominantly the **Kidney Disease: Improving Global Outcomes (KDIGO)** criteria.

#### KDIGO Diagnostic Definition of AKI

An individual is diagnosed with AKI if **any one** of the following criteria is fulfilled:

1. Increase in serum creatinine ($\text{SCr}$) by $\ge 0.3\text{ mg/dL}$ ($\ge 26.5\text{ }\mu\text{mol/L}$) within 48 hours.
2. Increase in $\text{SCr}$ to $\ge 1.5$ times baseline, known or presumed to have occurred within the prior 7 days.
3. Urine output $< 0.5\text{ mL/kg/h}$ for $> 6$ hours.

#### KDIGO Staging System

|Stage|Serum Creatinine Criteria|Urine Output Criteria|
|:--|:--|:--|
|**Stage 1**|$1.5\text{ to }1.9\text{ times baseline}$ **OR** absolute increase $\ge 0.3\text{ mg/dL}$ ($\ge 26.5\text{ }\mu\text{mol/L}$)|$< 0.5\text{ mL/kg/h}$ for $6\text{ to }12\text{ hours}$|
|**Stage 2**|$2.0\text{ to }2.9\text{ times baseline}$|$< 0.5\text{ mL/kg/h}$ for $\ge 12\text{ hours}$|
|**Stage 3**|$\ge 3.0\text{ times baseline}$ **OR** increase in $\text{SCr}$ to $\ge 4.0\text{ mg/dL}$ ($\ge 353.6\text{ }\mu\text{mol/L}$) **OR** initiation of Renal Replacement Therapy (RRT) **OR** in patients $< 18\text{ years}$, decrease in eGFR to $< 35\text{ mL/min/1.73 m}^2$|$< 0.3\text{ mL/kg/h}$ for $\ge 24\text{ hours}$ **OR** Anuria for $\ge 12\text{ hours}$|

_Note on Historical Classifications:_ The KDIGO guidelines unify and harmonize earlier criteria, including the **RIFLE** classification (_Risk, Injury, Failure, Loss, End-stage_) and the **AKIN** (_Acute Kidney Injury Network_) criteria.

---

### Novel Biomarkers of Renal Tubular Damage #pgmedicine 

Serum creatinine is a functional marker of glomerular filtration rather than a direct cellular injury marker; it exhibits a diagnostic lag of 24 to 48 hours following acute damage. Novel structural biomarkers enable early detection before a measurable decline in GFR:

- **Neutrophil Gelatinase-Associated Lipocalin (NGAL):** A 25-kDa protein synthesized by injured tubular epithelial cells and neutrophils; detectable in urine and plasma within 2 hours of ischemic or nephrotoxic injury.
- **Kidney Injury Molecule-1 (KIM-1):** A type-1 transmembrane glycoprotein upregulated in the proximal convoluted tubule following ischemic or nephrotoxic insults (e.g., cisplatin).
- **Cell Cycle Arrest Biomarkers ($\text{IGFBP7} \times \text{TIMP-2}$):** Combination of urinary _tissue inhibitor of metalloproteinase-2_ and _insulin-like growth factor-binding protein 7_; indicates G1 cell-cycle arrest in tubular cells under cellular stress.
- **Liver-Type Fatty Acid-Binding Protein (L-FABP) & Interleukin-18 (IL-18):** Early urinary markers reflecting proximal tubular ischemic injury and inflammatory cascades.

---

### Etiological Classification and Pathophysiology

> [!Warning] Diagram alert: 
> Algorithm for classifying prerenal intrinsic and postrenal acute kidney injury

```mermaid
graph TD
    AKI[Acute Kidney Injury] --> PR[Prerenal Azotemia 40-80%]
    AKI --> IN[Intrinsic Renal Disease]
    AKI --> PO[Postrenal Obstruction <5%]

    PR --> PR1[Intravascular Hypovolemia]
    PR --> PR2[Decreased Effective Arterial Blood Volume]
    PR --> PR3[Altered Hemodynamics / Autoregulation Failure]

    IN --> ATN[Acute Tubular Necrosis ~90%]
    IN --> AIN[Acute Interstitial Nephritis]
    IN --> GN[Glomerulonephritis / Vasculitis]
    IN --> VASC[Renal Vascular / Microangiopathy]

    ATN --> ATN_ISCH[Ischemic: Shock, Sepsis, Cross-clamping]
    ATN --> ATN_TOX[Nephrotoxic: Aminoglycosides, Cisplatin, Contrast, Myoglobin]

    PO --> URET[Bilateral Ureteric Obstruction]
    PO --> BLAD[Bladder Outlet Obstruction: BPH, Stricture, Neurogenic Bladder]
```

#### 1. Prerenal Azotemia

Prerenal azotemia results from compromised renal perfusion and inadequate intraglomerular hydrostatic pressure without intrinsic structural damage to the renal parenchyma.

- **Intravascular Volume Depletion:** Hemorrhage, gastrointestinal fluid losses (severe vomiting, diarrhea), cutaneous losses (burns), excessive diuresis, and third-space fluid sequestration (pancreatitis, crush trauma, bowel obstruction).
- **Decreased Effective Circulatory Arterial Volume:** Advanced congestive heart failure (_Cardiorenal Syndrome_), decompensated liver cirrhosis with splanchnic arterial vasodilation (_Hepatorenal Syndrome_), and systemic vasodilation in sepsis.
- **Impaired Renal Hemodynamic Autoregulation:**
    - Normally, intraglomerular capillary hydrostatic pressure is preserved via **afferent arteriolar vasodilation** (mediated by prostaglandins and nitric oxide) and **efferent arteriolar vasoconstriction** (mediated by angiotensin II).
    - **NSAIDs:** Inhibit cyclooxygenase enzymes, suppressing vasodilatory prostaglandin synthesis ($\text{PGE}_2, \text{PGI}_2$), leading to unmitigated afferent arteriolar vasoconstriction.
    - **ACE Inhibitors (ACE-I) and ARBs:** Inhibit angiotensin II synthesis or block its $\text{AT}_1$ receptor, preventing compensatory efferent arteriolar vasoconstriction. This precipitates an acute drop in transcapillary filtration pressure, especially in the presence of bilateral renal artery stenosis or preexisting hypovolemia.
    - **Calcineurin Inhibitors (Cyclosporine, Tacrolimus):** Cause direct, potent vasoconstriction of afferent arterioles.

> [!Warning] Diagram alert: 
> Renal autoregulation and sites of drug interference

#### 2. Intrinsic (Renal) AKI

Intrinsic AKI reflects primary structural and functional lesions within the kidney parenchyma, anatomically divided into tubules, interstitium, vessels, and glomeruli.

- **Acute Tubular Necrosis (ATN) / Acute Tubular Injury (ATI):** Accounts for approximately 90% of intrinsic AKI cases.
    - _Ischemic ATN:_ Caused by severe, prolonged renal hypoperfusion or septic shock. The **S3 segment of the proximal straight tubule (pars recta)** and the **medullary thick ascending limb of Henle (mTAL)** are exceptionally vulnerable due to high baseline metabolic oxygen demand and low baseline medullary oxygen tension.
    - _Exogenous Nephrotoxic ATN:_ Aminoglycosides (accumulate in proximal tubular lysosomes, causing non-oliguric injury), cisplatin (direct tubular necrosis), amphotericin B (tubular membrane disruption and intense vasoconstriction), and iodinated radiocontrast media (medullary hypoxia combined with direct reactive oxygen species generation).
    - _Endogenous Nephrotoxic ATN:_
        - _Rhabdomyolysis:_ Muscle destruction releases massive quantities of myoglobin, causing intratubular precipitation (with Tamm-Horsfall protein/uromodulin in an acidic urine milieu), direct oxidative stress, and renal vasoconstriction.
        - _Hemolysis:_ Massive intravascular hemolysis releasing free hemoglobin.
        - _Tumor Lysis Syndrome:_ Massive release of intracellular purines metabolized into uric acid, crystallizing within distal tubules and collecting ducts.
        - _Multiple Myeloma:_ Free light chains (Bence Jones proteins) form obstructing intratubular casts (_cast nephropathy_).
- **Acute Interstitial Nephritis (AIN):**
    - Predominantly an allergic/hypersensitivity reaction characterized by interstitial edema and inflammatory infiltrates (lymphocytes, macrophages, plasma cells, and eosinophils) with tubulitis.
    - _Culprit Drugs (~70% of cases):_ $\beta$-lactams (methicillin, ampicillin), sulfonamides, fluoroquinolones, rifampin, NSAIDs, proton pump inhibitors (PPIs), and immune checkpoint inhibitors.
    - _Infections:_ Leptospirosis, _Legionella_, scrub typhus, cytomegalovirus.
    - _Autoimmune Disorders:_ Tubulointerstitial nephritis with uveitis (TINU), systemic lupus erythematosus (SLE), Sjögren's syndrome, and IgG4-related disease.
- **Glomerulonephritis and Vasculitis:**
    - Rapidly progressive glomerulonephritis (RPGN / Crescentic GN) mediated by anti-GBM disease (Goodpasture's), ANCA-associated vasculitides (granulomatosis with polyangiitis, microscopic polyangiitis), and immune-complex deposition (lupus nephritis, post-streptococcal GN, Henoch-Schönlein purpura / IgA vasculitis).
- **Renal Microvasculature and Large Vessel Occlusion:**
    - _Thrombotic Microangiopathies (TMA):_ Thrombotic thrombocytopenic purpura (TTP, deficient ADAMTS-13), hemolytic uremic syndrome (typical Shiga toxin-producing _E. coli_ O157:H7 or atypical complement regulatory mutations), and malignant hypertension.
    - _Atheroembolic Renal Disease:_ Dislodgement of cholesterol crystals into arcuate and interlobular renal arteries following vascular interventions or anticoagulation, characterized pathologically by biconvex needle-shaped cholesterol clefts.
    - _Bilateral Renal Artery Occlusion or Renal Vein Thrombosis_.

#### 3. Postrenal (Obstructive) AKI

Postrenal AKI occurs when there is acute, mechanical or functional obstruction to the unidirectional outflow of urine anywhere from the collecting systems to the urethral meatus.

- _Bilateral obstruction_ is necessary to cause azotemia unless the patient possesses a single functioning kidney or has severe preexisting CKD.
- **Causes:**
    - _Ureteric:_ Bilateral nephrolithiasis, extrinsic compression (pelvic malignancies, cervical carcinoma, retroperitoneal fibrosis, retroperitoneal lymphadenopathy).
    - _Bladder Outlet / Urethral:_ Benign prostatic hyperplasia (BPH), prostate adenocarcinoma, neurogenic bladder, urethral strictures, posterior urethral valves, and blocked Foley catheters.
- **Pathophysiology:**
    - Increased retrograde hydrostatic pressure upstream of the obstruction opposes net glomerular ultrafiltration pressure.
    - In the early phase ($< 24\text{ hours}$), afferent arteriolar dilation transiently maintains glomerular capillary pressure; subsequently, prolonged intrarenal vasoconstriction mediated by thromboxane $\text{A}_2$, angiotensin II, and endothelin causes a progressive reduction in renal blood flow and GFR.

---

### Phases of Acute Tubular Necrosis

When ATN develops, it characteristically transitions through three distinct clinical phases:

1. **Initiation Phase (Hours to Days):**
    - The period of toxic exposure or renal hypoperfusion leading to subclinical tubular epithelial injury and depletion of intracellular ATP.
    - GFR begins to fall, but serum creatinine has not yet reached diagnostic peak.
2. **Maintenance Phase (1 to 3 Weeks):**
    - Established parenchymal tubular epithelial cell injury.
    - GFR stabilizes at its lowest nadir; profound retention of urea, creatinine, and nitrogenous solutes.
    - Clinically manifests with oliguria (urine output $< 400\text{ mL/day}$) in classical ischemic ATN, although nephrotoxic ATN is frequently non-oliguric.
    - Complications of hyperkalemia, severe metabolic acidosis, and hypervolemia peak during this phase.
3. **Recovery Phase (Days to Weeks):**
    - Repair and regeneration of tubular epithelial cells on an intact basement membrane.
    - Characterized by **post-ATN diuresis** (polyuria) caused by delayed recovery of tubular concentrating and reabsorptive capacity, coupled with the osmotic diuretic effect of accumulated urea.
    - Carries high risks of hypovolemia, hypokalemia, hyponatremia, and hypomagnesemia.

---

### Diagnostic Evaluation and Urinary Indices
#### Urinalysis and Urine Microscopy
Microscopic examination of the centrifuged urinary sediment provides immediate localization of the kidney insult:

|Diagnostic Urinalysis Finding|Pathological Entity / Etiology|
|:--|:--|
|**Bland sediment, few hyaline casts**|Prerenal azotemia or Postrenal obstruction|
|**Muddy brown pigmented granular casts, renal tubular epithelial (RTE) cells & RTE casts**|Acute Tubular Necrosis (ATN)|
|**Dysmorphic red blood cells (acanthocytes) & RBC casts**|Acute Glomerulonephritis / Vasculitis|
|**White blood cell (WBC) casts, pyuria**|Acute Pyelonephritis, Acute Interstitial Nephritis|
|**Urinary eosinophils (Hansel or Wright stain)**|Acute Interstitial Nephritis, Atheroembolic disease (nonspecific)|
|**Envelope-shaped / needle-shaped calcium oxalate crystals**|Ethylene glycol intoxication|
|**Amorphous / rhomboid uric acid crystals**|Tumor Lysis Syndrome / Acute Urate Nephropathy|

#### Laboratory Indices Differentiating Prerenal Azotemia vs. Intrinsic ATN

Intact tubular epithelium under hypoperfusion avidly reabsorbs sodium and water under aldosterone and vasopressin stimulation. Conversely, necrotic tubular epithelium fails to concentrate urine or retain sodium.

|Diagnostic Index|Prerenal Azotemia|Intrinsic AKI (ATN)|
|:--|:--|:--|
|**BUN / Serum Creatinine Ratio**|$> 20 : 1$|$< 10\text{ to }15 : 1$|
|**Urine Sodium ($U_{Na}$)**|$< 20\text{ mEq/L}$ (often $< 10$)|$> 40\text{ mEq/L}$ (usually $> 20$)|
|**Fractional Excretion of Sodium ($FE_{Na}$)**|$< 1\%$|$> 2\%$ (consistently $> 1\%$)|
|**Fractional Excretion of Urea ($FE_{Urea}$)** _(useful if on diuretics)_|$< 35\%$|$> 50\%$|
|**Urine Osmolality**|$> 500\text{ mOsm/kg }H_2O$|$< 350\text{ mOsm/kg }H_2O$ (isosthenuric)|
|**Urine Specific Gravity**|$> 1.020$|$\approx 1.010$ (fixed isosthenuria)|
|**Urine / Plasma Creatinine Ratio**|$> 40$|$< 20$|
|**Renal Failure Index ($U_{Na} / [U_{Cr} / P_{Cr}]$)**|$< 1$|$> 1$|

#### Formula for Fractional Excretion of Sodium ($FE_{Na}$)

$$FE_{Na} = \frac{U_{Na} \times P_{Cr}}{P_{Na} \times U_{Cr}} \times 100\%$$

- **High-Yield Clinical Caveat ($FE_{Na} < 1\%$ in Intrinsic ATN):** $FE_{Na}$ can be $< 1\%$ in certain intrinsic renal causes characterized by intense preglomerular vasoconstriction, pigment injury, or patchy damage:
    - Contrast-induced nephropathy
    - Early rhabdomyolysis / myoglobinuric ATN
    - Acute glomerulonephritis
    - Early sepsis-associated AKI

#### Furosemide Stress Test (FST)

In euvolemic patients with early AKI, a standardized **Furosemide Stress Test** ($1.0\text{ mg/kg}$ in loop diuretic-naïve patients or $1.5\text{ mg/kg}$ in patients with prior loop diuretic exposure given IV) assesses tubular integrity. A urine output of $< 200\text{ mL}$ within the first 2 hours indicates severe tubular epithelial dysfunction and predicts progression to advanced Stage 3 AKI and the need for renal replacement therapy.

---

### Clinical Features and Systemic Complications

```mermaid
graph LR
    AKI_COMP[AKI Systemic Complications] --> HYPER_K[Hyperkalemia: Arrhythmias, Peaked T Waves]
    AKI_COMP --> ACIDOSIS[HAGMA: Kussmaul Respiration]
    AKI_COMP --> VOL_OVER[Volume Overload: Pulmonary Edema, HTN]
    AKI_COMP --> UREMIA[Uremic Syndrome: Pericarditis, Encephalopathy, Platelet Dysfunction]
    AKI_COMP --> ELEC[Divalent Ions: Hyperphosphatemia, Hypocalcemia]
```

1. **Hyperkalemia:** Impaired distal potassium excretion coupled with metabolic acidosis-driven intracellular-to-extracellular exchange ($H^+-K^+$ shift) leads to life-threatening cardiac conduction abnormalities (peaked T waves, PR prolongation, QRS widening, sine wave formation, ventricular fibrillation, and asystole).
2. **High Anion Gap Metabolic Acidosis (HAGMA):** Impaired renal excretion of fixed non-volatile acid anions (phosphates, sulfates, hippurate) and reduced proximal tubular bicarbonate reclamation and ammoniagenesis. Manifests clinically with tachypnea and deep Kussmaul breathing.
3. **Hypervolemia and Pulmonary Edema:** Oliguria and anuria lead to intravascular expansion, elevated jugular venous pressure, systemic arterial hypertension, dependent edema, and life-threatening hydrostatic pulmonary edema.
4. **Divalent Ion Derangements:** Hyperphosphatemia (reduced phosphate excretion) and hypocalcemia (reduced activation of 1,25-dihydroxyvitamin $\text{D}_3$ and metastatic calcium-phosphate tissue precipitation).
5. **Uremic Syndrome:**
    - _Cardiovascular:_ Uremic fibrinous pericarditis (friction rub, pleuritic chest pain, risk of cardiac tamponade).
    - _Neuromuscular:_ Uremic encephalopathy, asterixis ("flapping tremor"), confusion, hyperreflexia, and seizures.
    - _Hematologic:_ Platelet dysfunction secondary to uremic toxins interfering with platelet factor 3 and von Willebrand factor binding, causing mucosal hemorrhage, gastrointestinal bleeding, and ecchymoses.
    - _Gastrointestinal:_ Uremic fetor (ammoniacal breath), nausea, vomiting, anorexia, and gastritis.

---

### Comprehensive Management of AKI

#### 1. Hemodynamic Optimization and Fluid Resuscitation

- **Hypovolemic / Prerenal State:** Administer rapid IV fluid boluses using balanced isotonic crystalloids (e.g., Ringer's lactate, Plasma-Lyte) or $0.9\%$ normal saline.
    - Avoid hydroxyethyl starches (HES) and artificial colloids due to nephrotoxicity and increased mortality.
    - Large volumes of $0.9%\text{ NaCl}$ ($154\text{ mEq/L }Cl^-$) may provoke hyperchloremic metabolic acidosis and renal vasoconstriction; balanced solutions are preferred.
- **Euvolemic / Maintenance State:** Once intravascular volume is restored, restrict daily fluid intake strictly to **insensible losses ($400\text{ to }500\text{ mL/day}$) plus the measured previous 24-hour output** (urine, vomitus, stool, drains).
- **Hypervolemic State:** Institute fluid restriction and loop diuretics (furosemide $80\text{ to }200\text{ mg}$ IV bolus or continuous infusion). Discontinue diuretics if the patient remains unresponsive.
- **Vasopressors in Shock:** If hypotension persists despite adequate volume loading, initiate **norepinephrine** as the first-line vasopressor to restore mean arterial pressure ($\text{MAP} \ge 65\text{ mmHg}$) and maintain renal perfusion pressure. Low-dose "renal" dopamine has no proven therapeutic benefit and is contraindicated.

#### 2. Emergency Management of Severe Hyperkalemia ($K^+ > 6.5\text{ mEq/L}$ or ECG changes)

Therapy is structured into three physiological steps:

```mermaid
graph TD
    HYPERK[Severe Hyperkalemia] --> STEP1[Step 1: Stabilize Myocardium]
    HYPERK --> STEP2[Step 2: Intracellular Shift]
    HYPERK --> STEP3[Step 3: Eliminate Potassium]

    STEP1 --> CALC[IV Calcium Gluconate 10% 10 mL over 2-5 min]
    STEP2 --> INS[IV Regular Insulin 10 units + 50 mL 50% Dextrose]
    STEP2 --> NEB[Nebulized Salbutamol 10-20 mg]
    STEP2 --> BICARB[IV Sodium Bicarbonate if concurrent acidosis]
    STEP3 --> DIUR[Loop Diuretics Furosemide]
    STEP3 --> BIND[Potassium Binders: Patiromer, SZC, Kayexalate]
    STEP3 --> DIAL[Emergency Hemodialysis - Definitive]
```

- **Step 1: Membrane Potential Stabilization (Antagonize Cardiotoxicity)**
    - **$10\%$ Calcium Gluconate:** $10\text{ mL}$ IV over 2 to 5 minutes under continuous ECG monitoring. Stabilizes cardiac membrane excitability without altering serum potassium concentration. Onset: 1 to 3 minutes; duration: 30 to 60 minutes. Can repeat once after 5 minutes if ECG abnormalities persist.
- **Step 2: Intracellular Potassium Shift (Redistribution)**
    - **Insulin and Glucose:** $10\text{ units}$ of regular insulin IV accompanied by $50\text{ mL}$ of $50\%$ dextrose (or $100\text{ mL}$ of $25\%$ dextrose). Insulin stimulates the $\text{Na}^+/\text{K}^+\text{-ATPase}$ pump, driving potassium into cells. Onset: 15 to 30 minutes; duration: 4 to 6 hours.
    - **Nebulized $\beta_2$-Agonist (Salbutamol):** $10\text{ to }20\text{ mg}$ in $4\text{ mL}$ normal saline nebulized over 10 minutes. Synergistic with insulin in stimulating $\text{Na}^+/\text{K}^+\text{-ATPase}$.
    - **Intravenous Sodium Bicarbonate:** $50\text{ to }100\text{ mEq}$ ($8.4\%$) IV over 10 to 15 minutes, indicated if metabolic acidosis is present.
- **Step 3: Potassium Removal from the Body (Elimination)**
    - **Loop Diuretics:** Furosemide promotes kaliuresis in patients with residual urine output.
    - **Gastrointestinal Potassium Exchange Binders:**
        - _Sodium Zirconium Cyclosilicate (SZC)_ or _Patiromer_.
        - _Sodium/Calcium Polystyrene Sulfonate (Kayexalate / Calcium Resonium):_ $15\text{ to }30\text{ g}$ orally or as retention enema.
    - **Hemodialysis:** The definitive and most rapid modality for refractory hyperkalemia.

#### 3. Correction of Acidosis and Divalent Ion Abnormalities

- **Metabolic Acidosis:** Administer IV sodium bicarbonate only when severe ($\text{pH} < 7.15\text{ to }7.20$ or serum $\text{HCO}_3^- < 15\text{ mEq/L}$). Target serum bicarbonate is $18\text{ to }20\text{ mEq/L}$. Monitor closely for hypocalcemic tetany and sodium/volume overload.
- **Hyperphosphatemia:** Dietary phosphate restriction and oral phosphate binders taken with meals (calcium acetate, calcium carbonate, or sevelamer carbonate).
- **Hypocalcemia:** Asymptomatic hypocalcemia should not be treated aggressively due to the risk of tissue calcium-phosphate precipitation; symptomatic hypocalcemia (tetany, seizures) is managed with IV calcium gluconate.

#### 4. Nutritional and Supportive Care

- **Caloric Requirement:** Provide $20\text{ to }30\text{ kcal/kg/day}$ predominantly via carbohydrates and fats to minimize endogenous muscle protein breakdown.
- **Protein Intake:** Avoid severe protein restriction. In non-catabolic AKI, maintain $0.8\text{ to }1.0\text{ g/kg/day}$; in hypercatabolic AKI or patients on RRT, provide $1.2\text{ to }1.7\text{ g/kg/day}$.
- **Medication Stewardship:** Immediately discontinue avoidable nephrotoxic agents (NSAIDs, aminoglycosides, contrast agents) and adjust dosages and dosing intervals of all renally excreted drugs based on measured or estimated GFR.

---

### Renal Replacement Therapy (RRT)

#### Indications for Acute Dialysis

The decision to start emergent dialysis is clinical and based on refractory metabolic derangements rather than arbitrary serum urea or creatinine cutoffs.

> **Mnemonic for Dialysis Indications: "AEIOU"**
> 
> - **A — Acidosis:** Severe refractory metabolic acidosis ($\text{pH} < 7.15$, serum $\text{HCO}_3^- < 10\text{ to }12\text{ mEq/L}$) unresponsive to medical therapy.
> - **E — Electrolytes:** Severe, refractory hyperkalemia ($K^+ > 6.5\text{ mEq/L}$) with progressive ECG changes.
> - **I — Ingestions / Intoxications:** Toxic ingestions of dialyzable substances (_SLIME_: Salicylates, Lithium, Isopropanol, Methanol, Ethylene glycol).
> - **O — Overload:** Refractory hypervolemia and pulmonary edema unresponsive to diuretics.
> - **U — Uremia:** Symptomatic uremic manifestations, including uremic encephalopathy, uremic pericarditis/effusion, asterixis, and uremic bleeding diathesis.

#### Modalities of Acute Renal Replacement Therapy

|Modality|Clearance Mechanism|Clinical Indication / Advantages|Limitations / Disadvantages|
|:--|:--|:--|:--|
|**Intermittent Hemodialysis (IHD)**|Diffusion + Ultrafiltration|Highly efficient small solute and potassium clearance; sessions run $3\text{ to }4\text{ hours}$.|High risk of hypotension; risk of **Dialysis Disequilibrium Syndrome** due to rapid osmolar shifts.|
|**Continuous Renal Replacement Therapy (CRRT)** _(CVVH, CVVHD, CVVHDF)_|Convection (solvent drag) $\pm$ Diffusion|Ideal for **hemodynamically unstable** ICU patients, septic shock, cerebral edema, and large-volume fluid removal.|Requires continuous vascular access, intensive ICU monitoring, anticoagulation (regional citrate or heparin), and high financial cost.|
|**Sustained Low-Efficiency Dialysis (SLED)**|Diffusion + Ultrafiltration over extended time ($6\text{ to }12\text{ hours}$)|Hybrid therapy combining the hemodynamic stability of CRRT with the standard machinery and lower cost of IHD.|Requires specialized nursing schedules; slower acute clearance than standard IHD.|
|**Peritoneal Dialysis (PD)**|Diffusion + Convection across the peritoneal membrane|Preferred in neonates/pediatrics, absence of vascular access, or resource-limited settings.|Lower clearance rate; risk of bacterial peritonitis; contraindicated in recent major abdominal surgery.|

---

### Prognosis and Clinical Course
- **Mortality:** Uncomplicated community-acquired AKI carries an in-hospital mortality of $< 10\%$, whereas AKI in the ICU associated with septic shock and multiorgan failure carries a mortality exceeding $50\%\text{ to }70\%$.
- **Renal Recovery:** Most patients with intact baseline renal function who survive ischemic or toxic ATN recover sufficient native kidney function.
- **Long-Term Sequelae:** AKI and Chronic Kidney Disease (CKD) are interconnected syndromes. A single severe episode of AKI significantly increases the long-term risk of developing chronic hypertension, progressive CKD, and end-stage kidney disease (ESKD). Patients surviving AKI should undergo periodic follow-up evaluation of blood pressure, serum creatinine, and urinary albumin-to-creatinine ratio.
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
