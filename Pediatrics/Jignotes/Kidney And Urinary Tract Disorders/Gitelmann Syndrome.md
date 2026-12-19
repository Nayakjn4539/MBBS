---
status: pending
tags: []
subject: Pediatrics
topic: Kidney And Urinary Tract Disorders
up: 375
Date: 2026-11-06
Time: 07:47
video link:
---
# Gitelman Syndrome
Gitelman syndrome is an inherited renal tubular disorder characterized by electrolyte imbalances, specifically causing renal loss of ions and resulting in a ==hypokalemic metabolic alkalosis==. It produces a ==phenotypic presentation analogous to the chronic administration of a **thiazide diuretic**.==
The classical biochemical tetrad includes:
1. **Hypokalemia**
2. **Metabolic alkalosis**
3. **Hypomagnesemia**
4. **Hypocalciuria**
Patients typically maintain **normal to low-normal blood pressure** despite substantial secondary activation of the renin-angiotensin-aldosterone system (RAAS).
## Etiology and Pathogenesis
- **Inheritance Pattern:** ==Autosomal recessive==.
- **Gene Involved:** **$SLC12A3$** located on chromosome **16q13**.
- **Protein Encoded:** The apical electroneutral **Sodium-Chloride Cotransporter (NCCT)** (also known as NCC), which is selectively expressed in the epithelial cells of the early distal convoluted tubule.
- **Mutations:** Primarily loss-of-function missense, nonsense, frameshift, or splice-site mutations in the $SLC12A3$ gene. In a minor subset of patients, mutations in the basolateral chloride channel subunit **$CLCNKB$** or **$HNF1B$** produce phenotypic overlap.
## Pathophysiology

>[!Warning] Diagram alert: 
> Flowchart showing Ncct inactivation leading to secondary hyperaldosteronism, hypomagnesemia, and hypocalciuria in gitelman syndrome
```mermaid
graph TD
    %% Root Genetic Defect
    A["Inactivating Mutation in SLC12A3 Gene<br>(Chromosome 16q13)"] --> B["Loss of Apical Na+/Cl- Cotransporter (NCCT/NCC)<br>in Distal Convoluted Tubule (DCT)"]
    
    %% Primary Cellular Events
    B --> C["Impaired Luminal Na+ and Cl- Reabsorption in DCT"]
    
    %% Branching to the Three Parallel Pathways
    C --> D1
    C --> D2
    C --> D3

    %% Outer Wrapper Forces Side-by-Side Alignment
    subgraph Parallel_Pathways[" "]
        direction LR

        %% Pathway 1 (Left Column)
        subgraph Pathway_1["Pathway 1: RAAS Activation & Volume Contraction"]
            direction TB
            D1["PATHWAY 1: Salt Wasting & Volume Contraction"] --> E1["Renal NaCl and Solute Wasting in Urine"]
            E1 --> F1["Mild Extracellular Fluid (ECF) Volume Contraction"]
            F1 --> G1["Stimulation of Juxtaglomerular Apparatus"]
            G1 --> H1["Secondary Hyperreninemic Hyperaldosteronism"]
            H1 --> I1["Increased Distal Delivery of Na+ and Water to Late DCT / CCD"]
            I1 --> J1["Enhanced ENaC Activity in Principal Cells"]
            J1 --> K1["Generation of Lumen-Negative Transepithelial Potential"]
        end

        %% Pathway 2 (Middle Column)
        subgraph Pathway_2["Pathway 2: Distal Calcium Hyperabsorption"]
            direction TB
            D2["PATHWAY 2: Calcium Transport Alteration"] --> E2["Decreased Intracellular Na+ Concentration in DCT Cells"]
            E2 --> F2["Basolateral 3Na+/Ca2+ Exchanger (NCX1) Activation"]
            F2 --> G2["Extrusion of Ca2+ into Interstitium & Apical Membrane Hyperpolarization"]
            G2 --> H2["Opening and Upregulation of Apical TRPV5 Ca2+ Channels"]
            H2 --> I2["Marked Increase in Transcellular Calcium Reabsorption"]
            I2 --> J2["Marked Hypocalciuria<br>(Absence of Nephrocalcinosis)"]
        end

        %% Pathway 3 (Right Column)
        subgraph Pathway_3["Pathway 3: TRPM6 Dysfunction & Hypomagnesemia"]
            direction TB
            D3["PATHWAY 3: Magnesium Wasting & Channel Downregulation"] --> E3["Chronic Absence of NCCT Transport Function"]
            E3 --> F3["Structural Atrophy and Remodeling of DCT Epithelium"]
            F3 --> G3["Downregulation of Apical TRPM6 Magnesium Channels"]
            G3 --> H3["Severe Impairment of Active Mg2+ Reabsorption"]
            H3 --> I3["Renal Magnesium Wasting<br>(Elevated FE-Mg > 4%)"]
            I3 --> J3["Refractory Hypomagnesemia"]
            J3 --> K3["Secondary Chondrocalcinosis / Tetany"]
        end
    end

    %% Downstream Continuation (M1 declared FIRST so it sits on the LEFT)
    K1 --> M1["Increased H+ Secretion via H+-ATPase<br>in Alpha-Intercalated Cells"]
    K1 --> L1["Increased K+ Secretion via ROMK<br>(Renal Potassium Wasting)"]
    
    %% Pathway 3 Connects Cleanly to L1 Without Crossing M1
    J3 -.->|"Disinhibits ROMK & Worsens"| L1

    M1 --> O1["Metabolic Alkalosis<br>(Elevated Serum Bicarbonate)"]
    L1 --> N1["Hypokalemia<br>(Muscle Weakness, Cramps, Fatigue)"]

    %% Clean Transparent Styling for Outer Wrapper
    style Parallel_Pathways fill:none,stroke:none
```
The pathophysiological cascade is driven by the failure of solute transport across the DCT epithelium:

1. **Impaired NaCl Reabsorption:** Loss of functional NCCT prevents the electroneutral uptake of filtered sodium ($\text{Na}^+$) and chloride ($\text{Cl}^-$) from the tubular lumen into the DCT cell.
2. **Mild ECF Volume Contraction and RAAS Activation:** The persistent urinary loss of $\text{Na}^+$ and $\text{Cl}^-$ induces mild extracellular fluid (ECF) volume contraction. This reduction in effective circulating arterial volume stimulates the juxtaglomerular apparatus, triggering **secondary hyperreninemic hyperaldosteronism**.
3. **Hypokalemic Metabolic Alkalosis:** Enhanced delivery of sodium and tubular fluid to the aldosterone-stimulated late DCT and cortical collecting duct (CCD) accelerates $\text{Na}^+$ uptake via the epithelial sodium channel (ENaC). This creates a lumen-negative transepithelial potential that drives excessive urinary secretion of:
    - **Potassium ($\text{K}^+$)** via the renal outer medullary potassium (ROMK) channels, causing ==**renal potassium wasting and hypokalemia**.==
    - **Hydrogen ions ($\text{H}^+$)** via apical $\text{H}^+$-ATPase pumps in $\alpha$-intercalated cells, generating ==**metabolic alkalosis**.==
4. **Mechanism of Hypocalciuria (Crucial Hallmark):**
    - Impaired intracellular $\text{Na}^+$ entry via NCCT lowers intracellular^[this is sodium in kidney cells and not serum/blood] sodium concentration, which enhances the activity of the basolateral $3\text{Na}^+/\text{Ca}^{2+}$^[located in late DCT and CT] exchanger (NCX1).^[kidney cells have lost sodium, blood has little less than normal sodium, urine has high sodium which leads to hyperpolarization]
    - The resulting hyperpolarization of the luminal cell membrane opens apical calcium channels (TRPV5), markedly increasing transcellular calcium reabsorption.
    - Hence, urinary calcium excretion drops drastically, leading to ==**hypocalciuria**== and **absence of nephrocalcinosis**.
5. **Mechanism of Hypomagnesemia:**
    - Active magnesium reabsorption in the DCT occurs transcellularly via the apical **TRPM6** channel.
    - Chronic NCCT dysfunction and structural atrophy of DCT cells cause down-regulation of TRPM6 channels, causing severe renal magnesium wasting and persistent ==**hypomagnesemia**==.
    - Hypomagnesemia further worsens hypokalemia by impairing intracellular $\text{Na}^+/\text{K}^+$-ATPase and disinhibiting ROMK channels.
## Clinical Features
Gitelman syndrome is classically diagnosed later in life compared to Bartter syndrome, typically presenting during **adolescence or early adulthood**. The clinical course is generally milder, although electrolyte imbalances can provoke distressing symptoms.
### 1. Neuromuscular Manifestations
- **Fatigue and Muscle Weakness:** Often chronic, pervasive, and out of proportion to physical exertion.
- **Muscle Cramps and Spasms:** Severe calf or hand cramps, aggravated by cold exposure, sweating, or gastrointestinal illness.
- **Tetany and Paresthesias:** Intermittent carpopedal spasm, numbness, tingling sensations in the perioral region and extremities, and positive **Chvostek** and **Trousseau signs** (accentuated by combined [[hypocalcemia]]/[[hypomagnesemia]] and alkalosis).
- **Paralysis:** Rare episodes of hypokalemic episodic quadriparesis or flaccid paralysis.
### 2. Cardiovascular Manifestations
- **Blood Pressure:** Normal or low-normal; orthostatic hypotension and dizziness are common due to mild chronic volume contraction.
- **Arrhythmias:** Palpitations, ventricular extrasystoles, and prolonged QTc intervals predisposing to life-threatening **Torsades de Pointes**.
### 3. Joint and Musculoskeletal Manifestations
- **Chondrocalcinosis (Pseudogout):** Deposition of calcium pyrophosphate dihydrate (CPPD) crystals in joint cartilage and synovial fluid (most commonly the knees, wrists, and metacarpophalangeal joints). This is a direct consequence of long-standing hypomagnesemia.
### 4. Renal and Fluid Balance Features
- **Polyuria and Polydipsia:** Present but notably **less severe** than in Bartter syndrome, as medullary concentrating ability is preserved.
- **Nocturia and Salt Craving:** Patients frequently demonstrate voluntary intake of high-salt foods (e.g., pickles, chips).
- **Nephrocalcinosis / Nephrolithiasis:** **Absent** due to marked hypocalciuria.
### 5. Pediatric age group
*   **Constitutional Symptoms**: [[Vomiting]] and fatigue are common presentations.
*   **Growth and Vitals**: Polyuria and [[failure to thrive]] are much less pronounced than in other tubulopathies. Patients characteristically maintain a **normal or low [[blood pressure]]** despite the activation of compensatory systems.
## Diagnostic Evaluation and Laboratory Findings
### 1. Serum Chemistry
- **Serum Potassium ($\text{K}^+$):** Reduced, typically $< 3.5\text{ mEq/L}$ (often $2.0 \text{ to } 3.0\text{ mEq/L}$).
- **Serum Magnesium ($\text{Mg}^{2+}$):** Low, typically $< 1.5\text{ mg/dL}$ ($< 0.6\text{ mmol/L}$) in $> 95\%$ of patients.
- **Arterial Blood Gas (ABG):** Metabolic alkalosis with elevated serum bicarbonate ($\text{HCO}_3^- > 28\text{ mEq/L}$) and blood $\text{pH} > 7.45$.
- **Serum Sodium and Chloride:** Normal or low-normal serum sodium; hypochloremia.
- **Serum Calcium:** Usually normal or low-normal total/ionized calcium.
- **Renin and Aldosterone:** High plasma renin activity (PRA) and elevated serum aldosterone.
### 2. Urine Biochemistry
- **Urine Chloride ($\text{Cl}^-$):** Elevated ($> 20 \text{ to } 40\text{ mEq/L}$), reflecting renal chloride wasting and classifying GS under **chloride-unresponsive / resistant metabolic alkalosis**.
- **Urine Potassium ($\text{K}^+$):** Inappropriately high in the presence of hypokalemia:
    - 24-hour urine $\text{K}^+ > 25\text{ to } 30\text{ mEq/day}$
    - Spot urinary $\text{K}^+/\text{creatinine}$ ratio $> 13\text{ mmol/g}$ ($> 1.5\text{ mmol/mmol}$)
    - Transtubular potassium gradient (TTKG): $$ \text{TTKG} = \frac{[\text{K}^+]_{\text{urine}} \times \text{Osm}_{\text{serum}}}{[\text{K}^+]_{\text{serum}} \times \text{Osm}_{\text{urine}}} > 4 $$ An inappropriately high TTKG ($> 4$) in the setting of hypokalemia confirms renal potassium wasting.
- **Urine Calcium Excretion:** **Markedly low (Hypocalciuria)**:
    - 24-hour urinary calcium $< 2\text{ mg/kg/day}$
    - Urinary calcium-to-creatinine ratio: $$ \frac{\text{Urine } \text{Ca}^{2+}}{\text{Urine Creatinine}} < 0.20 \text{ (mg/mg) or molar ratio } < 0.15 $$
- **Fractional Excretion of Magnesium ($\text{FE}_{\text{Mg}}$):** Inappropriately elevated ($> 4\%$) despite hypomagnesemia: $$ \text{FE}_{\text{Mg}} = \frac{[\text{Mg}^{2+}]_{\text{urine}} \times [\text{Creatinine}]_{\text{plasma}}}{0.7 \times [\text{Mg}^{2+}]_{\text{plasma}} \times [\text{Creatinine}]_{\text{urine}}} \times 100\% $$
### 3. Electrocardiogram (ECG)
Changes typical of hypokalemia and hypomagnesemia:
- Flattening or inversion of T waves
- ST-segment depression
- Prominent U waves
- Prolonged QTc interval predisposing to ventricular arrhythmias
### 4. Imaging and Ancillary Tests
- **Renal Ultrasonography:** Normal renal architecture; **no nephrocalcinosis** and no renal cysts.
- **Urinary Diuretic Screen:** Mandatory to exclude surreptitious loop or thiazide diuretic abuse, which biochemically mimics Gitelman syndrome.
- **Genetic Testing:** Direct sequencing of the $SLC12A3$ gene to confirm biallelic pathogenic mutations.

> [!warning] Diagram Alert
> diagnostic algorithm flowchart showing the evaluation of hypokalemia with normal/low blood pressure, branching into metabolic acidosis versus alkalosis, and further differentiating Gitelman syndrome from Bartter syndrome based on calcium and magnesium levels

#### **Differential Diagnosis**
Gitelman syndrome must be differentiated from other causes of hypokalemic metabolic alkalosis with normal or low blood pressure.

| Parameter | Gitelman Syndrome | Bartter Syndrome | Thiazide Diuretic Abuse | Surreptitious Vomiting | Cystic Fibrosis |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Site of Defect** | Distal Convoluted Tubule (DCT) | Thick Ascending Limb (TALH) | Inhibits NCCT in DCT | Upper GI Tract (Gastric mucosa) | Sweat / Exocrine Glands |
| **Mutated Gene / Target** | *SLC12A3* (NCCT) | *SLC12A1* (NKCC2), *KCNJ1* (ROMK), *CLCNKB*, *BSND*, *MAGED2* | NCCT protein | H⁺/Cl⁻ loss in gastric juice | *CFTR* (Cl⁻ channel defect) |
| **Age of Onset** | Adolescence or adulthood (mild) | Antenatal, neonatal, or early infancy (severe) | Variable (adults) | Variable (often young females / bulimia) | Infancy or early childhood |
| **Blood Pressure** | Normal to low | Normal to low | Normal to low (orthostatic) | Normal to low (hypovolemic) | Normal to low (hypovolemic) |
| **Urine Calcium Excretion** | **Low (Hypocalciuria)** | **High (Hypercalciuria)** | Low (Hypocalciuria) | Variable / normal | Normal to low |
| **Nephrocalcinosis** | **Absent** | **Common** | Absent | Absent | Absent |
| **Serum Magnesium** | **Consistently low** | Normal to mildly low | Normal to low | Normal | Normal |
| **Urine Chloride** | > 20 mEq/L (High) | > 20 mEq/L (High) | High (active); low (post-clearance) | **< 10 to 20 mEq/L (Low)** | **< 10 to 20 mEq/L (Low)** |
| **Urine Diuretic Screen** | Negative | Negative | **Positive for thiazides** | Negative | Negative |
| **Urine Concentrating Defect** | Mild / preserved | Severe (hyposthenuria) | Variable | Preserved | Preserved |

#### **Mnemonic**
To remember the features of Gitelman syndrome, remember that the defective NCCT channel makes the kidney act like it is on a **THIAZIDE** diuretic, plus low **M**agnesium:
*   **T** - **Tetany**
*   **H** - **Hypokalemia**
*   **I** - **Inherited** ([[autosomal recessive]])
*   **A** - **Adolescent onset**
*   **Z** - **Zero hypercalciuria** (calcium is retained)
*   **I** - **Increased urinary chloride** (>20 mEq/L)
*   **D** - **Distal tubule** defect
*   **E** - **Elevated pH** (**Metabolic Alkalosis**)
*   **M** - **Hypomagnesemia**

## Management and Therapeutic Interventions
Gitelman syndrome is a lifelong genetic disease. The therapeutic goal is **not necessarily normalization** of serum potassium and magnesium levels, but rather symptom relief and prevention of life-threatening cardiac dysrhythmias.
### 1. Dietary Modifications
- **High Salt and Fluid Intake:** Liberal dietary sodium chloride intake and adequate hydration to counteract ongoing renal salt wasting and reduce the stimulus for secondary hyperaldosteronism.
- **Potassium- and Magnesium-Rich Diet:** Bananas, citrus fruits, nuts, beans, and leafy green vegetables.
### 2. Magnesium Supplementation (First Priority)
Because hypomagnesemia causes end-organ resistance to potassium correction and perpetuates urinary $\text{K}^+$ wasting, **magnesium must always be corrected first or concurrently**.
- **Oral Formulations:** Preferred for maintenance. Formulations such as magnesium aspartate, magnesium chloride, or magnesium oxide (or slow-release organic salts).
    - Initial target: $20 \text{ to } 30\text{ mmol/day}$ ($40 \text{ to } 60\text{ mEq/day}$) of elemental magnesium in divided doses.
    - _Limiting Side Effect:_ Osmotic diarrhea occurs at higher doses.
- **Intravenous Magnesium:** Indicated for severe, acute neuromuscular irritability (tetany) or ventricular arrhythmias:
    - Magnesium sulfate ($\text{MgSO}_4$) or magnesium chloride ($\text{MgCl}_2$) given slowly intravenously with continuous ECG monitoring.
### 3. Potassium Replacement
- **Oral Potassium Chloride (KCl):**
    - Preferred salt because chloride repletion is essential to correct metabolic alkalosis.
    - Dose: Usually $1 \text{ to } 3\text{ mEq/kg/day}$ (often $40 \text{ to } 100\text{ mEq/day}$) administered in divided doses.
    - Enteric-coated or wax-matrix sustained-release tablets minimize gastrointestinal ulceration and nausea.
- **Intravenous Potassium:** Reserved for cardiac arrhythmias, profound weakness, or paralysis:
    - Administer in **normal saline** (avoid dextrose-containing solutions initially, as insulin release shifts $\text{K}^+$ into cells and precipitously worsens hypokalemia).
    - Infusion rate should not exceed $10 \text{ to } 20\text{ mEq/hour}$ via peripheral veins ($< 40\text{ mEq/L}$ concentration) under continuous cardiac monitoring.
### 4. Pharmacologic Interventions
When oral electrolyte replacement fails to control symptoms or causes intolerable gastrointestinal side effects:
- **Potassium-Sparing Diuretics (Aldosterone Antagonists / ENaC Blockers):**
    - **Amiloride:** Direct ENaC blocker; highly preferred because it conserves both $\text{K}^+$ and $\text{Mg}^{2+}$ in the collecting duct without inducing anti-androgenic adverse effects.
    - **Spironolactone / Eplerenone:** Mineralocorticoid receptor antagonists; reduce $\text{K}^+$ and $\text{H}^+$ secretion driven by secondary hyperaldosteronism.
    - _Precaution:_ Monitor blood pressure closely to avoid aggravating hypotension.
- **Renin-Angiotensin System Blockers:**
    - **ACE Inhibitors (e.g., Enalapril) or ARBs:** Lower aldosterone production and diminish distal $\text{K}^+$ wasting. Used with extreme caution due to the risk of symptomatic hypotension.
- **Prostaglandin Synthase Inhibitors (NSAIDs):**
    - Unlike Bartter syndrome (where indomethacin is a primary therapy), NSAIDs offer **limited efficacy** in Gitelman syndrome because renal prostaglandin overproduction is minimal. They may occasionally be used if severe salt wasting persists.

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
