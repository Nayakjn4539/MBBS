---
status: pending
tags: []
subject: General Medicine
topic: Renal
up: 19
Date: 2026-11-17
Time: 17:22
video link:
---
# Gitelman Syndrome
![[Gitelmann Syndrome]]

# Barter Syndrome
![[Barter Syndrome]]

# Liddle Syndrome
## 1. Overview & Core Definition
- **Definition:** **Liddle syndrome** (also termed _pseudoaldosteronism_) is a rare, monogenic, ==autosomal dominant== form of endocrine hypertension characterized by constitutive activation of renal sodium reabsorption.
- **Hallmark Clinical Triad:** Early-onset severe hypertension, hypokalemia, and metabolic alkalosis.
- **Endocrine Hallmark:** **Hyporeninemic hypoaldosteronism** (simultaneously suppressed plasma renin activity and suppressed circulating aldosterone levels).
- **The "Pseudoaldosteronism" Paradox:** The clinical and biochemical phenotype precisely mimics primary mineralocorticoid excess (Conn's syndrome); however, mineralocorticoid receptors are neither activated nor stimulated, and circulating aldosterone levels are profoundly low.
## 2. Molecular Genetics & Etiology
- **Mode of Inheritance:** Autosomal dominant with variable clinical penetrance.
- **Genetic Loci:** Mutations localized to chromosome 16p12.1.
- **Genes Implicated:**
    - _SCNN1B_ (encodes the $\beta$-subunit of the epithelial sodium channel, ENaC).
    - _SCNN1C_ (encodes the $\gamma$-subunit of ENaC).
    - Rarely, mutations in _SCNN1A_ (encoding the $\alpha$-subunit).
- **Nature of Mutations:** Gain-of-function mutations comprising deletions, frameshifts, or missense point mutations within the cytoplasmic carboxyl-terminal (C-terminus) tail of the $\beta$ or $\gamma$ subunits.
- **Critical Target:** Disruption or deletion of the proline-rich regulatory sequence known as the **PY motif** (Pro-Pro-Pro-x-Tyr sequence).

---

## 3. Pathophysiology

>[!Warning] Diagram alert: 
>Cortical collecting duct principal cell enac channel regulation and nedd4 interaction in liddle syndrome
```mermaid
graph TD
    %% =========================================================================
    %% SECTION 1: CCD PRINCIPAL CELL & NORMAL PHYSIOLOGICAL REGULATION
    %% =========================================================================
    CCD["Cortical Collecting Duct (CCD) Principal Cell"] --> ENaC_Normal["Normal ENaC Complex (α, β, γ Subunits)<br/>Possesses Intracellular C-Terminal 'PY' Motifs (PPPxY)"]
    ENaC_Normal --> Nedd4_Binding["NEDD4-2 Ubiquitin Ligase Interaction<br/>WW Domains Bind ENaC 'PY' Motifs"]
    Nedd4_Binding --> Degradation["Targeted Ubiquitination & Endocytosis<br/>Proteasomal & Lysosomal Degradation Controls Channel Density"]

    %% =========================================================================
    %% SECTION 2: LIDDLE SYNDROME GENETIC DEFECT & MOLECULAR PATHOLOGY
    %% =========================================================================
    Liddle_Gene["Liddle Syndrome: Autosomal Dominant Mutation<br/>(Gain-of-Function in SCNN1B or SCNN1G Genes)"] --> PY_Mutation["Truncation or Missense Mutation of C-Terminal 'PY' Motif"]
    PY_Mutation --> Disrupted_Binding["Disruption of NEDD4-2 Binding<br/>WW Domains Fail to Recognize Mutant ENaC Subunits"]
    Disrupted_Binding --> Abolished_Internalization["Abolished Ubiquitination & Endocytosis<br/>Impaired Retrieval from Apical Membrane"]
    Abolished_Internalization --> Hyper_ENaC["Constitutive Overexpression of Apical ENaC<br/>Markedly Elevated Channel Density & Prolonged Open State"]

    %% =========================================================================
    %% SECTION 3: DOWNSTREAM ELECTROLYTE & HEMODYNAMIC CASCADE
    %% =========================================================================
    Hyper_ENaC --> Na_Influx["Excessive Uncontrolled Luminal Na⁺ Reabsorption<br/>(Basolateral Extrusion via 3Na⁺/2K⁺-ATPase Pump)"]
    Na_Influx --> Lumen_Negative["Generation of Lumen-Negative Transepithelial Potential Gradient"]

    Lumen_Negative --> K_Wasting["Enhanced Secretion of K⁺ into Lumen via Apical ROMK & BK Channels"]
    K_Wasting --> Hypokalemia["Profound Hypokalemia (Serum K⁺ < 3.5 mEq/L)"]

    Lumen_Negative --> H_Wasting["Enhanced Secretion of H⁺ into Lumen via Apical H⁺-ATPase in Intercalated Cells"]
    H_Wasting --> Met_Alkalosis["Severe Metabolic Alkalosis (Elevated Serum HCO₃⁻ & Arterial pH)"]

    Na_Influx --> ECFV_Expansion["Marked Renal Na⁺ & Water Retention<br/>Extracellular Fluid Volume (ECFV) Expansion & Hypervolemia"]
    ECFV_Expansion --> Hypertension["Severe Volume-Expanded Early-Onset Hypertension"]

    %% =========================================================================
    %% SECTION 4: ENDOCRINE FEEDBACK INHIBITION (AGAINST THE FLOW)
    %% =========================================================================
    ECFV_Expansion -.->|"Negative Feedback: High Perfusion Pressure at JGA"| Renin_Suppression["Suppressed Renin Secretion from Juxtaglomerular Apparatus (↓ PRA)"]
    Renin_Suppression -.->|"Negative Feedback: Reduced Angiotensin II Stimulus"| Aldo_Suppression["Suppressed Aldosterone Synthesis in Adrenal Zona Glomerulosa (↓ Aldosterone)"]
    Aldo_Suppression --> Endocrine_State["Endocrine Hallmark: Hyporeninemic Hypoaldosteronism ('Pseudoaldosteronism')"]
    Aldo_Suppression -.->|"Negative Feedback Loop: Low Aldosterone Fails to Downregulate Mutant ENaC"| Hyper_ENaC

    %% =========================================================================
    %% SECTION 5: CLINICAL SYMPTOMATIC MANIFESTATIONS (CONTROLLED VERTICAL STACKING)
    %% =========================================================================
    Hypertension --> Clin_Manifestations["Symptomatic Clinical Manifestations of Liddle Syndrome"]
    Hypokalemia --> Clin_Manifestations
    Met_Alkalosis --> Clin_Manifestations

    Clin_Manifestations --> Cat_CV["Fluid Volume & Cardiovascular Manifestations"]
    Cat_CV --> Sym_HTN["Refractory High Blood Pressure & Chronic Throbbing Headaches"]
    Sym_HTN --> Sym_LVH["Left Ventricular Hypertrophy & Early Cerebrovascular Accidents (Stroke)"]
    Sym_LVH --> Sym_Renal["Polyuria & Compensatory Polydipsia (Nephrogenic Diabetes Insipidus d/t Hypokalemia)"]

    Clin_Manifestations --> Cat_Neuro["Neuromuscular & Electrolyte Manifestations"]
    Cat_Neuro --> Sym_Weakness["Generalized Muscle Weakness, Severe Fatigue & Hyporeflexia"]
    Sym_Weakness --> Sym_Paralysis["Painful Muscle Cramps, Fasciculations & Episodic Flaccid Paralysis"]
    Sym_Paralysis --> Sym_Tetany["Neuromuscular Irritability, Paresthesias & Tetany (Alkalosis ↓ Free Ionized Ca²⁺)"]
    Sym_Tetany --> Sym_Arrhythmia["Palpitations, Syncope & Ventricular Arrhythmias (ECG: U-Waves & QT Prolongation)"]

    %% =========================================================================
    %% SECTION 6: DIAGNOSTIC DECISION & COMPREHENSIVE TREATMENT (YES/NO NODES)
    %% =========================================================================
    Endocrine_State --> Decision_Trial{"Diagnostic Therapeutic Trial:<br/>Does Blood Pressure & Hypokalemia Respond to Spironolactone?"}

    Decision_Trial -->|"Yes"| Node_Yes["Yes: Blood Pressure & Serum Potassium Normalize"]
    Node_Yes --> Tx_Yes["Diagnosis: Primary Hyperaldosteronism (Conn Syndrome or Bilateral Hyperplasia)<br/>Treatment: Mineralocorticoid Receptor Antagonists (Spironolactone or Eplerenone) or Surgical Adrenalectomy"]

    Decision_Trial -->|"No"| Node_No["No: Unresponsive to Mineralocorticoid Receptor Blockade"]
    Node_No --> Tx_No["Diagnosis: Confirmed Liddle Syndrome (ENaC Gain-of-Function)<br/>Treatment: Specific ENaC Inhibitors (Amiloride 5–10 mg/day or Triamterene) Combined with Strict Dietary Sodium Restriction"]

    %% =========================================================================
    %% LINK STYLING RULES
    %% Green = Normal forward flow of physiology & disease progression
    %% Orange = Negative feedback loops & actions going against the flow
    %% =========================================================================
    linkStyle default stroke:#2E7D32,stroke-width:2px,fill:none;
    linkStyle 15,16,18 stroke:#E65100,stroke-width:2.5px,stroke-dasharray: 5 5,fill:none;

    %% Node Styling
    classDef default fill:#FAFAFA,stroke:#37474F,stroke-width:1.5px,color:#212121;
    classDef mut fill:#FFEBEE,stroke:#C62828,stroke-width:2px,color:#B71C1C;
    classDef path fill:#E1F5FE,stroke:#0277BD,stroke-width:1.5px,color:#01579B;
    classDef feedback fill:#FFF3E0,stroke:#E65100,stroke-width:1.5px,color:#BF360C;
    classDef symp fill:#F3E5F5,stroke:#7B1FA2,stroke-width:1.5px,color:#4A148C;
    classDef dec fill:#FFF9C4,stroke:#F57F17,stroke-width:2px,color:#E65100;
    classDef tx fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px,color:#1B5E20;

    class Liddle_Gene,PY_Mutation,Disrupted_Binding,Abolished_Internalization mut;
    class Hyper_ENaC,Na_Influx,Lumen_Negative,K_Wasting,H_Wasting,ECFV_Expansion path;
    class Renin_Suppression,Aldo_Suppression,Endocrine_State feedback;
    class Cat_CV,Sym_HTN,Sym_LVH,Sym_Renal,Cat_Neuro,Sym_Weakness,Sym_Paralysis,Sym_Tetany,Sym_Arrhythmia symp;
    class Decision_Trial,Node_Yes,Node_No dec;
    class Tx_Yes,Tx_No tx;
```
### Physiological ENaC Regulation
- The epithelial sodium channel (ENaC) is expressed on the apical (luminal) membrane of principal cells in the late distal convoluted tubule (DCT), connecting tubule (CNT), and cortical collecting duct (CCD).
- Under physiological conditions, intracellular ENaC abundance is regulated by the ubiquitin ligase **Nedd4** (_neural precursor cell expressed developmentally down-regulated protein 4_). #pgmedicine 
- The WW domains of Nedd4 recognize and bind specifically to the conserved **PY motif** on the C-terminus of ENaC subunits.
- Binding promotes ubiquitination of ENaC, targeting the channel for endocytosis, membrane retrieval, and subsequent lysosomal/proteasomal degradation.

### Molecular Defect in Liddle Syndrome
1. **Loss of Nedd4 Binding:** Mutations truncate or alter the PY motif on the $\beta$ or $\gamma$ subunits, abrogating the binding of Nedd4 to ENaC.
2. **Impaired Endocytosis & Channel Retention:** The channel escapes ubiquitin-mediated retrieval and degradation, becoming trapped at the luminal membrane.
3. **Constitutive Channel Activation:** ENaC channel density at the apical surface increases dramatically, and the channel remains locked in an open conformation for prolonged periods.

### Downstream Hemodynamic and Electrolyte Derangements
- **Excessive Sodium Reabsorption & Volume Expansion:**
    - Unchecked, constitutive apical $\text{Na}^+$ reabsorption causes continuous sodium and water retention.
    - Extracellular fluid volume (ECFV) and effective circulating volume expand, leading to systemic volume-dependent hypertension.
- **Lumen-Negative Transepithelial Potential:**
    - Rapid electrogenic entry of cationic $\text{Na}^+$ through apical ENaC leaves chloride behind, generating an accentuated lumen-negative potential difference across the tubular lumen.
    - This lumen negativity creates a strong electrical driving gradient that draws intracellular potassium ($\text{K}^+$) out of principal cells into the tubular lumen via apical potassium channels (ROMK and BK channels), resulting in severe kaliuresis and hypokalemia.
- **Generation of Metabolic Alkalosis:**
    - The accentuated negative luminal voltage concurrently stimulates electrogenic proton ($\text{H}^+$) excretion via apical $\text{H}^+$-ATPase pumps located in adjacent $\alpha$-intercalated cells.
    - Concomitant hypokalemia shifts systemic $\text{H}^+$ into intracellular compartments and upregulates renal ammoniagenesis and bicarbonate reabsorption, generating and sustaining hypochloremic metabolic alkalosis.
- **Suppression of the Renin-Angiotensin-Aldosterone System (RAAS):**
    - Chronic intravascular volume expansion increases renal afferent arteriolar perfusion pressure and sodium delivery to the macula densa.
    - Juxtaglomerular apparatus (JGA) release of renin is shut down (markedly suppressed Plasma Renin Activity, PRA).
    - The absence of angiotensin II, combined with hypervolemia and atrial natriuretic peptide (ANP) release, profoundly suppresses aldosterone secretion from the adrenal zona glomerulosa (suppressed Plasma Aldosterone Concentration, PAC).
- **Aldosterone Escape / Absence of Peripheral Edema:**
    - Despite sustained sodium retention and volume expansion, patients typically do **not** exhibit overt generalized peripheral edema.
    - High systemic blood pressure and expanded intravascular volume provoke _pressure natriuresis_ and downregulate proximal tubular sodium reabsorption, balancing net intake and output at the expense of severe hypertension.

---

## 4. Clinical Features & Presentation

- **Age of Onset:** Typically childhood, adolescence, or early adult life (often presenting as pediatric or young-onset essential-type hypertension).
- **Cardiovascular Manifestations:**
    - Moderate-to-severe, early-onset hypertension, frequently refractory to standard multiple-drug antihypertensive regimens.
    - Accelerated vascular remodeling, early left ventricular hypertrophy (LVH), congestive heart failure, and premature cerebrovascular accidents (early hemorrhagic or ischemic stroke).
- **Neuromuscular Manifestations (Hypokalemia & Alkalosis-Related):**
    - Muscle fatigue, generalized proximal weakness, and myopathy.
    - Episodic flaccid quadriparesis or hypokalemic paralysis during severe drops in serum potassium.
    - Muscle cramps, numbness, and paresthesias.
    - Tetany and carpopedal spasms, precipitated by metabolic alkalosis reducing the fraction of free ionized calcium ($\text{Ca}^{2+}$).
- **Renal Symptoms:**
    - Polyuria and compensatory polydipsia caused by hypokalemia-induced renal tubular injury and acquired nephrogenic diabetes insipidus (resistance of collecting ducts to vasopressin/ADH).
    - Chronic hypokalemic nephropathy predisposing to progressive interstitial fibrosis and renal function loss.
- **Electrocardiographic (ECG) Findings:**
    - Prominent U waves, flattening or inversion of T waves, ST-segment depression, and prolonged QU/QT intervals.
    - Predisposition to polymorphic ventricular tachyarrhythmias, premature ventricular complexes, and Torsades de Pointes.

---

## 5. Diagnostic Workup & Laboratory Findings
### Routine Biochemical Profile
- **Serum Potassium:** Hypokalemia ($< 3.5\text{ mmol/L}$), often severe ($< 2.5\text{ to }3.0\text{ mmol/L}$).
- **Serum Bicarbonate & Arterial Blood Gas:** Elevated $\text{HCO}_3^-$ ($> 28\text{ to }32\text{ mmol/L}$) with systemic alkalemia ($\text{pH} > 7.45$) indicative of metabolic alkalosis.
- **Serum Sodium:** Normal to high-normal (maintained by fluid shifts and secondary osmotic thirst equilibrium).
- **Serum Magnesium:** Frequently low (hypomagnesemia secondary to hypervolemic renal solute clearance).
### Endocrine Evaluation
- **Plasma Renin Activity (PRA):** Undetectable or profoundly suppressed ($< 1.0\text{ ng/mL/hr}$).
- **Plasma Aldosterone Concentration (PAC):** Markedly suppressed ($< 5\text{ ng/dL}$ or $< 140\text{ pmol/L}$).
- **Aldosterone-to-Renin Ratio (ARR):** Low or non-diagnostic, distinctly ruling out aldosterone-producing adenoma (Conn's syndrome), where ARR is markedly elevated.
### Urinary Electrolyte & Steroid Profiling
- **Urinary Potassium Excretion:** Inappropriately elevated kaliuresis ($> 30\text{ mmol/24 hr}$ or spot urine $\text{K}^+/\text{creatinine} > 2.5\text{ mmol/mmol}$ or $> 13\text{ mEq/g}$ creatinine) despite systemic hypokalemia.
- **Urinary Chloride:** Elevated ($> 20\text{ to }40\text{ mmol/L}$), consistent with saline-unresponsive, volume-expanded metabolic alkalosis.
- **24-Hour Urinary Free Cortisol & Steroid Metabolites (GC/MS):** Completely normal.
    - Urinary free cortisol-to-cortisone ratio is **normal** (excludes Syndrome of Apparent Mineralocorticoid Excess / $11\beta\text{-HSD2}$ defect).
    - Deoxycorticosterone (DOC) and 18-hydroxycorticosteroid levels are **normal** (excludes Congenital Adrenal Hyperplasia and DOC-producing adrenal tumors).

### Confirmatory Genetic Testing
- Direct Sanger sequencing or multigene targeted next-generation sequencing (NGS) panels identifying pathogenic heterozygous gain-of-function variants in _SCNN1B_ or _SCNN1C_.

---

## 6. Differential Diagnosis of Hypokalemic Hypertension 

> [!Warning] Diagram alert: 
> Diagnostic algorithmic approach to hypokalemic hypertension differentiating liddle syndrome from primary aldosteronism and same

|Clinical Condition|Primary Molecular / Pathophysiologic Defect|Plasma Renin (PRA)|Plasma Aldosterone (PAC)|Key Differentiating Markers & Clinical Clues|Response to Spironolactone|Response to Amiloride / Triamterene|
|:--|:--|:--|:--|:--|:--|:--|
|**Liddle Syndrome**|Gain-of-function mutation in _SCNN1B_ / _SCNN1C_ (ENaC PY-motif deletion)|Low (Suppressed)|Low (Suppressed)|Normal urinary cortisol/cortisone ratio; positive genetic test|**No Response** (Ineffective)|**Marked Clinical & Biochemical Remission**|
|**Primary Aldosteronism (Conn's)**|Aldosterone-producing adenoma (APA) or bilateral adrenal hyperplasia (IHA)|Low (Suppressed)|**High**|Elevated ARR ($> 30\text{ to }50$); adrenal CT / AVS positive|**Positive Response** (Antihypertensive & K-sparing)|Responsive (acts downstream)|
|**Syndrome of Apparent Mineralocorticoid Excess (SAME)**|Autosomal recessive deficiency of $11\beta\text{-HSD2}$ (or licorice / carbenoxolone abuse)|Low (Suppressed)|Low (Suppressed)|Markedly elevated urinary cortisol-to-cortisone ratio; hypercalciuria|**Positive Response** (Blocks cortisol from MR)|Responsive|
|**Glucocorticoid-Remediable Aldosteronism (GRA / FH-I)**|Chimeric _CYP11B1_ / _CYP11B2_ gene (ACTH-regulated aldosterone synthesis)|Low (Suppressed)|High / Inappropriately Normal|Elevated 18-hydroxycortisol and 18-oxocortisol; suppressed by low-dose dexamethasone|Positive Response|Responsive|
|**Renovascular Hypertension (RAS)**|Renal artery stenosis causing renal hypoperfusion|**High**|**High** (Secondary Aldosteronism)|Asymmetric kidney size on imaging; abdominal bruit; renal duplex / CTA positive|Variable|Variable|
|**Bartter & Gitelman Syndromes**|Loss-of-function in NKCC2/ROMK (Bartter) or NCC (Gitelman)|**High**|**High**|**Normal to Low Blood Pressure**; salt wasting|Not indicated for hypertension|Contraindicated (exacerbates salt loss)|
## 7. Management & Therapeutic Interventions
### Pharmacotherapy: Targeted ENaC Blockade
- **Drug of Choice:** Direct inhibitors of the luminal epithelial sodium channel.
    - **Amiloride:** Initial dose $5\text{ to }10\text{ mg}$ orally twice daily; titrated up to $10\text{ to }40\text{ mg/day}$ based on blood pressure and serum potassium normalization.
    - **Triamterene:** Alternative direct ENaC blocker ($100\text{ to }200\text{ mg/day}$ orally in divided doses).
- **Mechanism of Action:**
    - By directly obstructing the ENaC pore, these agents abolish abnormal sodium entry across the luminal membrane.
    - Elimination of electrogenic $\text{Na}^+$ uptake collapses the negative luminal electrical potential, eliminating the driving force for $\text{K}^+$ and $\text{H}^+$ wasting.
    - Leads to prompt natriuresis, normalization of blood pressure, correction of hypokalemia, and resolution of metabolic alkalosis.
### Ineffectiveness of Aldosterone Antagonists
- **Mineralocorticoid Receptor Antagonists (Spironolactone, Eplerenone) ARE COMPLETELY INEFFECTIVE**.
- **Reasoning:** ENaC is constitutively locked in an open state due to a structural intrinsic protein defect, independent of aldosterone signaling; circulating aldosterone is already physiologically suppressed to near-zero levels, leaving no ligand for spironolactone to displace.
- A lack of response to high-dose spironolactone coupled with an immediate therapeutic response to amiloride serves as a diagnostic clinical trial for Liddle syndrome.

### Dietary & Supportive Modifications
- **Strict Sodium Restriction:**
    - Dietary sodium reduction limits the amount of $\text{Na}^+$ delivered to the distal nephron, reducing the substrate available for electrogenic reabsorption and lessening potassium excretion.
- **Potassium Repletion:**
    - Oral $\text{KCl}$ supplementation during the acute initiation phase until amiloride stabilizes whole-body potassium stores.
- **Drugs to Avoid:**
    - Thiazide and loop diuretics are strictly contraindicated as monotherapy; by increasing distal sodium delivery and flow rate, they exacerbate severe kaliuresis, hypokalemia, and alkalosis.

### Definitive / Surgical Management

- **Adrenalectomy is Contraindicated:** The adrenal glands are structurally normal and hypersecretion is not present; surgical adrenal exploration or resection provides no therapeutic benefit.
- **Renal Transplantation:**
    - In patients with end-stage renal disease (ESRD) resulting from long-standing hypertensive nephrosclerosis or hypokalemic nephropathy, **renal transplantation is fully curative** of the channelopathy.
    - The transplanted donor allograft carries wild-type _SCNN1B_ / _SCNN1C_ genes with intact Nedd4-mediated ENaC internalization, restoring normal hormonal regulation of sodium and potassium excretion.

---

## 8. High-Yield Exam Summary & Mnemonics

### Key Clinical Diagnostic Summary

```mermaid
flowchart TD
    A["<b>Gain-of-Function Mutation in ENaC</b><br/>(SCNN1A, SCNN1B, or SCNN1G)"] --> B["Constitutively Active ENaC<br/>(Impaired degradation/internalization)"]
    
    B --> C["Excessive Na+ Reabsorption & Water Retention"]
    B --> D["Increased K+ and H+ Secretion in Collecting Duct"]
    
    C --> E["<b>Early-Onset Severe Hypertension</b><br/>(Volume Expansion)"]
    D --> F["<b>Hypokalemic Metabolic Alkalosis</b>"]
    
    E --> G["Negative Feedback on RAAS"]
    G --> H["<b>Suppressed Renin (Low PRA)</b>"]
    G --> I["<b>Suppressed Aldosterone (Low PAC)</b>"]
    
    I -. "Low Aldosterone Fails to Downregulate<br/>Mutant ENaC" .-> B
    
    B --> J{"<b>Treatment Response</b>"}
    J -- "<b>Cured / Controlled by:</b><br/>Direct ENaC Blockers" --> K["<b>Amiloride / Triamterene</b><br/>(Blocks mutant channel directly)"]
    J -- "<b>Resistant to:</b><br/>MR Antagonists" --> L["<b>Spironolactone</b><br/>(Ineffective; aldosterone is already low)"]

    style A fill:#f9d5e5,stroke:#333,stroke-width:2px
    style E fill:#eeac99,stroke:#333,stroke-width:2px
    style F fill:#eeac99,stroke:#333,stroke-width:2px
    style H fill:#e06377,stroke:#333,stroke-width:2px
    style I fill:#e06377,stroke:#333,stroke-width:2px
    style K fill:#d5f4e6,stroke:#333,stroke-width:2px
    style L fill:#ffcccb,stroke:#333,stroke-width:2px
```

### High-Yield Mnemonic

- **"LIDDLE" Syndrome:**
    - **L** – **L**ow Renin & **L**ow Aldosterone (_Pseudoaldosteronism_)
    - **I** – **I**nherited **I**ncreased ENaC activity (Autosomal dominant gain-of-function)
    - **D** – **D**ecreased Nedd4 degradation (Disrupted PY motif)
    - **D** – **D**istal $\text{K}^+$ and $\text{H}^+$ wasting (Hypokalemia + Metabolic alkalosis)
    - **L** – **L**evels of blood pressure are high (Severe early-onset hypertension)
    - **E** – **E**NaC blockers (**A**miloride / Triamterene) cure it; **E**xclude Spironolactone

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
