---
status: pending
tags: []
subject: General Medicine
topic: Endocrine
up: 8
Date: 2026-10-14
Time: 22:32
video link:
---
# Conn's Syndrome (Primary Hyperaldosteronism)
- **Primary hyperaldosteronism (Conn's Syndrome)** is an endocrine disorder characterized by the autonomous, excessive production of aldosterone from the adrenal cortex (specifically the _zona glomerulosa_) independent of the renin-angiotensin-aldosterone system (RAAS), leading to feedback suppression of plasma renin activity (PRA).
- The condition was first described by **Jerome W. Conn in 1954**.
- It represents the **most common surgical and endocrine cause of secondary hypertension**, accounting for $5\%$ to $12\%$ of all hypertensive individuals and up to $20\%$ of patients with treatment-resistant hypertension.
## Etiology & Genetic Classification
Primary hyperaldosteronism encompasses a spectrum of solitary neoplastic and diffuse hyperplastic adrenocortical conditions:
1. **Aldosterone-Producing Adenoma (APA / Conn's Syndrome Proper)**:
    - Accounts for $30\%$ to $40\%$ of cases.
    - Macroscopically presents as a solitary, small ($<2\text{ cm}$), well-circumscribed, lipid-rich, golden-yellow ("canary yellow") cortical tumor.
    - Driven by acquired somatic mutations in genes encoding ion channels or ATPases, most commonly $KCNJ5$ (encoding the GIRK4 potassium channel, seen in $\sim 40\%$ of APAs), $ATP1A1$ ($\text{Na}^+/\text{K}^+$-ATPase $\alpha_1$ subunit), $ATP2B3$ ($\text{Ca}^{2+}$-ATPase), and $CACNA1D$ (voltage-gated calcium channel). These mutations induce membrane depolarization, calcium influx, and $CYP11B2$ (aldosterone synthase) overexpression.
2. **Bilateral Adrenal Hyperplasia (Idiopathic Hyperplasia - IAH)**:
    - Accounts for approximately $60\%$ of cases.
    - Characterized by diffuse or micronodular hyperplasia of the zona glomerulosa in both adrenal glands.
3. **Primary (Unilateral) Adrenal Hyperplasia (PAH / UAH)**:
    - A rare entity ($<2\%$) where micro- or macronodular hyperplasia is confined strictly to a single adrenal gland.
4. **Adrenocortical Carcinoma (ACC)**:
    - Extremely rare cause ($<1\%$), characterized by large ($>4–6\text{ cm}$), heterogeneous, malignant adrenal masses.
5. **Familial Hyperaldosteronism (FH) Syndromes**:
    - **FH Type I (Glucocorticoid-Remediable Aldosteronism - GRA)**: Inherited in an autosomal dominant pattern. Caused by an unequal crossing over on chromosome 8 that creates a chimeric gene fusing the ACTH-responsive $CYP11B1$ ($11\beta$-hydroxylase) promoter to the $CYP11B2$ (aldosterone synthase) coding region. Aldosterone synthesis is erroneously driven by ACTH rather than Angiotensin II and is remediable with exogenous glucocorticoid therapy.
    - **FH Type II**: Caused by germline $CLCN2$ chloride channel mutations.
    - **FH Type III**: Caused by germline $KCNJ5$ mutations, presenting with severe early-onset primary aldosteronism and massive bilateral hyperplasia.
    - **FH Type IV**: Caused by germline $CACNA1H$ mutations.

---
## Pathophysiology & Aldosterone Escape Phenomenon
### Mechanism of Action at the Renal Tubule
1. **Receptor Binding**: Aldosterone freely diffuses across cell membranes and binds to cytosolic **Mineralocorticoid Receptors (MR)** in principal cells (P-cells) of the cortical collecting duct.
2. **Gene Expression & Ion Transport**: The hormone-receptor complex translocates to the nucleus to induce **Aldosterone-Induced Proteins (AIP)**. This upregulates:
    - Apical **Epithelial Sodium Channels (ENaC)**.
    - Apical **Renal Outer Medullary Potassium (ROMK)** channels.
    - Basolateral **$\text{Na}^+/\text{K}^+$-ATPase** pumps.
    - Active proton secretion via $\text{H}^+$-ATPase in neighboring $\alpha$-intercalated cells.
3. **Electrolyte Shifts**: $\text{Na}^+$ and water are aggressively reabsorbed from the tubular lumen into the peritubular capillaries, while $\text{K}^+$ and $\text{H}^+$ ions are excreted into urine.

$$\text{Aldosterone Hypersecretion} \longrightarrow \uparrow \text{Na}^+ \text{\&} \text{H}_2\text{O Reabsorption} + \uparrow \text{K}^+ \text{\&} \text{H}^+ \text{ Excretion}$$
### Pathophysiology of Clinical Features
- **Hypertension**: $\text{Na}^+$ retention causes expansion of extracellular fluid (ECFV) and intravascular plasma volume, leading to elevated systemic vascular resistance and diastolic/systolic hypertension.
- **Aldosterone Escape Phenomenon**: Despite continuous sodium reabsorption, **marked clinical edema is characteristically ABSENT**. Volume expansion increases cardiac atrial stretch, stimulating the release of **Atrial Natriuretic Peptide (ANP)**. ANP acts on the renal tubules to induce pressure natriuresis and diuresis, maintaining a steady state that caps volume expansion and prevents overt fluid overload.
- **Hypokalemia**: Chronic renal potassium wasting leads to total body potassium depletion.
- **Metabolic Alkalosis**: Increased renal $\text{H}^+$ secretion, along with intracellular shift of $\text{H}^+$ in response to hypokalemia, causes hypokalemic metabolic alkalosis.

>[!Warning] Diagram alert: 
>Flowchart showing pathophysiology of Conn syndrome from mineralocorticoid receptor activation to sodium retention, volume expansion, aldosterone escape, hypokalemia, and metabolic alkalosis.
```mermaid
graph TD
    %% 1. Primary Etiology & Receptor Activation
    A["Conn Syndrome (Primary Hyperaldosteronism)"] --> B["Autonomous Secretion of Aldosterone"]
    B --> C["Mineralocorticoid Receptor (MR) Activation in Renal Tubules"]

    %% 2. Establish clean downward lines for parallel pathophysiological branches from MR Activation
    C --> D1["Sodium & Water Retention"]
    C --> D2["Potassium Excretion & Hypokalemia"]
    C --> D3["Hydrogen Ion Secretion & Metabolic Alkalosis"]

    %% Force strict vertical stacking using invisible links
    D1 ~~~ D2
    D2 ~~~ D3

    %% 3. Branch 1: Sodium Retention, Volume Expansion & Aldosterone Escape
    D1 --> E1["Increased ENaC & Na+/K+-ATPase Activity in Principal Cells"]
    E1 --> F1["Renal Na+ & Passive Water Reabsorption"]
    F1 --> G1["ECF & Intravascular Volume Expansion"]
    G1 --> H1["Systemic Hypertension"]
    G1 --> I1["Increased Atrial Stretch & Renal Perfusion Pressure"]

    %% Vertical alignment for parallel outcomes of volume expansion
    H1 ~~~ I1

    I1 --> J1["ANP Release & Pressure Natriuresis"]
    J1 --> K1["Aldosterone Escape (Restores Na+ Balance & Prevents Overt Edema)"]

    %% 4. Branch 2: Hypokalemia Pathophysiology
    D2 --> E2["ROMK & BK Channel Mediated Renal K+ Wasting"]
    E2 --> F2["Serum Potassium Depletion (Hypokalemia)"]
    F2 --> G2["Neuromuscular Weakness, Fatigue & Polyuria"]

    %% 5. Branch 3: Metabolic Alkalosis Pathophysiology
    D3 --> E3["H+-ATPase Mediated H+ Secretion in α-Intercalated Cells"]
    E3 --> F3["Renal H+ Loss & Net HCO3- Gain"]
    F3 --> G3["Metabolic Alkalosis"]
```

---

## 4. Clinical Features

|System|Clinical Manifestation|Pathophysiologic Mechanism|
|:--|:--|:--|
|**Cardiovascular**|Resistant Diastolic & Systolic Hypertension|ECF expansion, increased total peripheral resistance|
|**Cardiovascular**|Left Ventricular Hypertrophy (LVH) & Myocardial Fibrosis|Direct profibrotic & proinflammatory actions of excess aldosterone on MR|
|**Neuromuscular**|Muscle weakness, fatigue, cramps, paresthesias, periodic paralysis|Membrane hyperpolarization due to severe extracellular hypokalemia|
|**Neuromuscular**|Carpopedal spasm, tetany, positive Chvostek/Trousseau signs|Alkalosis-induced decrease in ionized calcium ($\text{Ca}^{2+}$) binding|
|**Renal**|Polyuria, polydipsia, nocturia|Hypokalemic nephropathy causing tubular resistance to ADH (Nephrogenic Diabetes Insipidus)|
|**Physical Exam**|**Absence of peripheral edema**|ANP-mediated natriuresis (Aldosterone Escape Phenomenon)|

---

## 5. Mnemonic
- **C** – **C**anary-yellow cortical tumor (Aldosterone-Producing Adenoma) / **C**ardiovascular remodeling (LVH)
- **O** – **O**utput of Potassium high ($\text{K}^+$ wasting $\rightarrow$ Severe muscle weakness & periodic paralysis)
- **N** – **N**o clinical edema (due to the **N**atriuretic ANP-mediated Aldosterone Escape)
- **N** – **N**owhere is Renin active (Suppressed Plasma Renin Activity)

---

## 6. Diagnostic Evaluation & Workup Algorithm

Diagnostic testing must be carried out in a structured 3-step sequence: **Screening $\rightarrow$ Confirmation $\rightarrow$ Subtype Localization**.

```mermaid
graph TD
    %% Define Nodes
    Start["[Hypertensive Patient]<br>(Resistant HTN, Hypokalemia, Young onset, Incidentaloma)"]
    Screen["[Step 1: Screening test - Morning ARR]<br>(PAC &ge; 15-20 ng/dL & PRA &lt; 1 ng/mL/hr)"]
    ARR_Low["ARR &lt; 20-30<br>(Primary Aldosteronism Unlikely)"]
    ARR_High["ARR &gt; 20-30<br>(Positive Screen)"]
    Confirm["[Step 2: Confirmatory Test]<br>(Saline Infusion Test)"]
    PA_RuleOut["PAC &lt; 5 ng/dL<br>(Rule Out PA)"]
    PA_Confirmed["PAC &gt; 5-10 ng/dL<br>(Confirmed Conn's)"]
    Imaging["[Step 3: Imaging - High-Res CT Adrenals]"]
    Age_Young["Age &lt; 40 yrs with Solitary<br>Unilateral Adenoma (&lt; 2 cm)"]
    Age_Old["Age &gt; 40 yrs OR Bilateral /<br>Equivocal CT Findings"]
    AVS["[Adrenal Vein Sampling (AVS)]"]
    Lat["Lateralized (&gt; 4:1 Ratio)"]
    NonLat["Non-Lateralized / Bilateral"]
    Surgery["[Unilateral Laparoscopic Adrenalectomy]"]
    Medical["[Medical Therapy with MRAs]"]

    %% Define Structure and Connections
    Start --> Screen
    Screen --> ARR_Low
    Screen --> ARR_High
    
    ARR_High --> Confirm
    Confirm --> PA_RuleOut
    Confirm --> PA_Confirmed
    
    PA_Confirmed --> Imaging
    Imaging --> Age_Young
    Imaging --> Age_Old
    
    Age_Old --> AVS
    AVS --> Lat
    AVS --> NonLat
    
    Age_Young --> Surgery
    Lat --> Surgery
    NonLat --> Medical

    %% Force Parallel Sibling Vertical Alignment
    ARR_Low ~~~ ARR_High
    PA_RuleOut ~~~ PA_Confirmed
    Age_Young ~~~ Age_Old
    Lat ~~~ NonLat
```

### Step 1: Initial Screening Test
- **Aldosterone-Renin Ratio (ARR)**: The single best initial screening test.
- **Method**: Blood drawn early in the morning from an ambulatory patient after being upright for at least 2 hours.

$$ARR = \frac{PAC\text{ (Plasma Aldosterone Concentration in ng/dL)}}{PRA\text{ (Plasma Renin Activity in ng/mL/hr)}}$$

- **Interpretation**:
    - Plasma Aldosterone Concentration (PAC) $\ge 15–20\text{ ng/dL}$ ($>450\text{ pmol/L}$).
    - Plasma Renin Activity (PRA) $<1.0\text{ ng/mL/hr}$.
    - **ARR $>20–30$** (or $>750\text{ pmol/L per ng/mL/h}$) indicates a positive screen.

#### Important Patient Preparation Rules for ARR:
1. **Hypokalemia**: Must be corrected with oral potassium supplements prior to testing, as hypokalemia directly suppresses aldosterone secretion (leading to false negatives).
2. **Medication Withdrawal**:
    - **Discontinue Mineralocorticoid Receptor Antagonists** (Spironolactone, Eplerenone) and potassium-sparing diuretics for at least **$4–6\text{ weeks}$**.
    - Discontinue $\beta$-blockers (cause false positives by suppressing renin) and ACE inhibitors/ARBs/diuretics (cause false negatives by elevating renin) for at least **$2\text{ weeks}$** if feasible.
    - **Safe alternative medications**: $\alpha_1$-adrenergic blockers (Prazosin, Doxazosin), non-dihydropyridine calcium channel blockers (Verapamil, Diltiazem), or Hydralazine.

---
### Step 2: Confirmatory Suppression Testing
Used to demonstrate autonomous aldosterone secretion that cannot be suppressed by volume expansion:
1. **Saline Infusion Test (SIT)**:
    - Patient receives $2\text{ L}$ of $0.9%$ Normal Saline intravenously over $4\text{ hours}$ in a recumbent position.
    - Post-infusion PAC $<5\text{ ng/dL}$ ($140\text{ pmol/L}$) rules out primary hyperaldosteronism; **PAC $>10\text{ ng/dL}$** confirms autonomous secretion.
2. **Oral Sodium Loading Test**:
    - High-sodium diet ($200\text{ mmol/day}$ NaCl) for $3\text{ days}$.
    - 24-hour urinary aldosterone $>12\mu\text{g/day}$ on day 3 confirms primary hyperaldosteronism.
3. **Fludrocortisone Suppression Test**:
    - Oral fludrocortisone ($0.1\text{ mg}$ q6h) plus oral NaCl for $4\text{ days}$; post-test upright PAC $>6\text{ ng/dL}$ confirms diagnosis.
4. **Captopril Suppression Test**:
    - Oral captopril ($25–50\text{ mg}$) administered; PAC remains elevated while PRA stays suppressed $1–2\text{ hours}$ post-dose.

---
### Step 3: Subtype Localization Studies
Once primary hyperaldosteronism is confirmed, localization determines whether surgical or medical therapy is indicated:
1. **High-Resolution Thin-Slice Adrenal CT / MRI**:
    - Initial imaging test of choice.
    - **Aldosterone-Producing Adenoma (APA)**: Typically appears as a small ($<2\text{ cm}$), smooth, homogenous, lipid-rich unilateral nodule with low unenhanced CT attenuation ($<10\text{ Hounsfield Units}$).
    - **Bilateral Hyperplasia (IAH)**: Displays normal morphology, subtle bilateral limb thickening, or bilateral micronodules.
2. **Adrenal Vein Sampling (AVS)**:
    - **GOLD STANDARD** for differentiating unilateral APA from bilateral hyperplasia.
    - **Indication**: Recommended in surgical candidates aged $>40\text{ years}$ or patients with non-diagnostic / bilateral CT findings, because non-functioning incidental adrenal adenomas are common in older age groups.
    - **Procedure**: Interventional radiologist cannulates both the right and left adrenal veins and the Inferior Vena Cava (IVC) to measure simultaneous aldosterone and cortisol levels.
    - **Calculation**: Cortisol levels verify correct venous catheter placement (adrenal vein to IVC cortisol ratio $>3:1$). A **lateralization ratio** (ipsilateral to contralateral aldosterone/cortisol ratio) **$>4:1$** confirms unilateral aldosterone hypersecretion amenable to cure by surgery.

---
## 7. Differential Diagnosis of Low-Renin Hypertension

|Feature|Conn's Syndrome (APA)|Bilateral Hyperplasia (IAH)|Glucocorticoid-Remediable Aldosteronism (GRA)|Liddle's Syndrome|Syndrome of Apparent Mineralocorticoid Excess (SAME)|Cushing's Syndrome|
|:--|:--|:--|:--|:--|:--|:--|
|**Renin Level**|Suppressed|Suppressed|Suppressed|Suppressed|Suppressed|Suppressed|
|**Aldosterone Level**|Elevated|Elevated|Elevated|Suppressed|Suppressed|Suppressed / Normal|
|**Etiology**|Zona glomerulosa adenoma|Bilateral nodular growth|$CYP11B1/CYP11B2$ gene fusion|Gain-of-function ENaC mutation|$11\beta$-HSD2 deficiency / licorice toxicity|Excess cortisol flooding MR|
|**Diagnostic Test**|High ARR, CT nodule, AVS lateralized|High ARR, AVS non-lateralized|Genetic test; $18\text{-hydroxycortisol}$ in urine|Genetic analysis; normal aldosterone|Elevated urine free cortisol/cortisone ratio|Elevated 24hr UFC, late night salivary cortisol|
|**Best Treatment**|Laparoscopic Adrenalectomy|Spironolactone / Eplerenone|Dexamethasone|Amiloride|Spironolactone / Dexamethasone|Resection of pituitary / adrenal tumor|

---
## 8. Management & Medical Interventions
### Surgical Management (Unilateral APA or PAH)
- **Treatment of Choice**: **Unilateral Laparoscopic Adrenalectomy**.
- **Preoperative Optimization**: Normalize blood pressure and correct hypokalemia using Spironolactone or Eplerenone for **$2–6\text{ weeks}$** prior to surgery.
- **Surgical Response**:
    - Corrects hypokalemia in $>95\%$ of patients.
    - Cures or significantly improves hypertension in $30\%$ to $70\%$ of cases. Persistent post-op hypertension is usually due to underlying coexistent essential hypertension or irreversible vascular damage.

---
### Medical Management (Bilateral Hyperplasia / Non-Surgical Candidates)
Surgery is **NOT indicated** for bilateral adrenal hyperplasia; medical therapy is the gold standard.
#### 1. Mineralocorticoid Receptor Antagonists (MRAs)
- **Spironolactone**:
    - **Mechanism**: Competitive antagonist of the intracellular mineralocorticoid receptor in the cortical collecting duct.
    - **Dose**: Starting dose $25–100\text{ mg/day}$ orally, titrated up to $400\text{ mg/day}$.
    - **Adverse Effects**: Non-selectively blocks androgen and progesterone receptors. Causes **gynecomastia** ($10–20\%$ of males), erectile dysfunction, decreased libido, and mastodynia/menstrual irregularities in females.
- **Eplerenone**:
    - **Mechanism**: Selective mineralocorticoid receptor antagonist.
    - **Dose**: $25–50\text{ mg}$ twice daily (up to $200\text{ mg/day}$).
    - **Advantage**: High specificity for mineralocorticoid receptors with minimal affinity for sex steroid receptors; **does NOT cause gynecomastia** or anti-androgenic side effects.
#### 2. Epithelial Sodium Channel (ENaC) Blockers
- **Amiloride**:
    - **Mechanism**: Directly blocks luminal ENaC channels in principal cells, decreasing sodium reabsorption and potassium wasting.
    - **Dose**: $5–10\text{ mg}$ twice daily.
    - **Indication**: Used as a second-line agent when patients cannot tolerate MRAs due to severe side effects.
#### 3. Glucocorticoid Therapy (for GRA / FH Type I)
- **Dexamethasone**: $0.125–0.5\text{ mg/day}$ orally or Hydrocortisone.
- **Mechanism**: Provides negative feedback suppression of pituitary ACTH secretion, turning off the chimeric $CYP11B1/CYP11B2$ gene and normalizing aldosterone synthesis.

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
