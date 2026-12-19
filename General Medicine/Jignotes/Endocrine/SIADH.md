---
status: pending
tags: []
subject: General Medicine
topic: Endocrine
up: 1.1
Date: 2026-10-13
Time: 17:05
video link:
---
# Syndrome of Inappropriate Antidiuretic Hormone Secretion (SIADH)
Antidiuretic hormone (ADH), also known as arginine vasopressin (AVP), is a nonapeptide synthesized in the magnocellular neurons of the supraoptic and paraventricular nuclei of the hypothalamus. It is transported via axoplasmic flow along the hypothalamo-hypophyseal tract and stored in neurosecretory granules in the posterior pituitary gland (neurohypophysis).

Under physiological conditions, ADH secretion is primarily governed by two main homeostatic mechanisms:
1. **Osmoregulation:** Hypothalamic osmoreceptors detect minute changes in plasma osmolality. An increase in plasma osmolality above the physiological set-point ($\approx 280 \text{ mOsm/kg}$) triggers ADH release to preserve free water.
2. **Volume Regulation:** Carotid sinus, aortic arch, and atrial baroreceptors detect reductions in arterial blood pressure or effective circulating volume. Hypovolemia and hypotension stimulate non-osmotic ADH secretion.
>[!Note]
>In co-existing Hypovolemic and Hypo-osmotic states volume overrides osmotic potential as a trigger for ADH release. For all mild-to-moderate changes, **osmotic potential remains the primary and prioritized regulator** of antidiuretic hormone (ADH) release.

## Mechanism of Action of ADH
- ADH binds selectively to **$V_2$ receptors** located on the basolateral membrane of principal cells in the renal late distal tubule and cortical/inner medullary collecting ducts.
- $V_2$ receptor stimulation activates membrane-bound adenylyl cyclase via $G_s$ proteins #pgphysio, increasing intracellular cyclic adenosine monophosphate (cAMP) levels.
- cAMP activates Protein Kinase A (PKA), which phosphorylates pre-formed **aquaporin-2 (AQP2)** water channel vesicles.
- Phosphorylated AQP2 channels undergo exocytosis and insert into the luminal (apical) membrane of principal cells, dramatically increasing apical water permeability in the ==late distal tubule and collecting duct== #pgphysio 
- Free water moves passively down the osmotic gradient from the tubule lumen into the hyperosmotic renal medullary interstitium and systemic circulation, resulting in concentrated urine and retention of free water.
![[Antidiuretic Hormone#Receptors and Mechanism of Action]]

---

## Pathophysiology of SIADH
SIADH is characterized by the unsuppressible, autonomous, or inappropriate secretion of ADH in the absence of hyperosmolality, hypovolemia, arterial hypotension, or physiological non-osmotic stimuli.
````mermaid
graph TD
    %% Node Definitions
    A(Inappropriate / Ectopic ADH Secretion)
    B(Increased Renal Water Reabsorption<br>V2 Receptors & AQP2)
    C(Retention of Free Water)
    D(Dilutional Hyponatremia &<br>Serum Hypo-osmolality)
    E(Transient ECF Volume Expansion)
    F(Increased GFR & ANP / BNP<br>Suppression of RAAS Axis)
    G(Secondary Renal Natriuresis<br>Urine Na+ > 30 mEq/L)
    H(EUVOLEMIC HYPOTONIC HYPONATREMIA<br>No Clinical Edema)

    %% Flow/Connections
    A --> B
    B --> C
    C --> D
    C --> E
    E --> F
    F --> G
    D --> H
    G --> H
````
The pathophysiological cascade unfolds in distinct phases:
1. **Water Retention & Dilutional Hyponatremia:** Sustained high levels of ADH cause relentless renal reabsorption of free water, causing total body water expansion, hemodilution, and hypo-osmolar hyponatremia.
2. **Transient ECF Expansion & Suppression of RAAS:** The increased extracellular fluid (ECF) volume stimulates cardiac stretch receptors, leading to the release of Atrial Natriuretic Peptide (ANP) and Brain Natriuretic Peptide (BNP). Concurrently, increased renal perfusion pressure suppresses the Renin-Angiotensin-Aldosterone System (RAAS).
3. **Secondary Natriuresis ("Vasopressin Escape"):** In response to ANP elevation and aldosterone suppression, the renal tubules decrease sodium reabsorption, causing marked natriuresis (urinary sodium excretion $U_{Na} > 30 \text{ mEq/L}$).
4. **Maintenance of Euvolemia:** Because the excreted sodium carries water with it and chronic exposure to high ADH leads to down-regulation of tubular AQP2 channels ("vasopressin escape"), ECF expansion stabilizes. Consequently, **patients with SIADH are clinically euvolemic** and do **not** manifest peripheral edema or hypertension.
## Etiology & Causes
SIADH is caused by a broad spectrum of underlying pathologies involving ectopic hormone production, central nervous system dysregulation, pulmonary diseases, or drug-induced mechanisms.

### Mnemonic for SIADH Causes: **"CAN'T DILUTE"**
- **C** — **C**ancer (Small cell lung carcinoma, head & neck, gastrointestinal)
- **A** — ==**A**ntidepressants & Anticonvulsants (SSRIs, Carbamazepine, Cyclophosphamide)== #pg 
- **N** — **N**eurological disorders (Stroke, Trauma, Meningitis, Tumors)
- **T** — **T**oxins & Chemotherapy (Cyclophosphamide, Vincristine)
- **D** — **D**rugs (Chlorpropamide, Opiates, MDMA)
- **I** — **I**nfections of lungs (Pneumonia, TB, Lung abscess)
- **L** — **L**ung mechanical stress (Positive pressure ventilation, Pneumothorax)
- **U** — **U**nderlying genetic gain-of-function ($AVPR2$ mutation / NSIAD)
- **T** — **T**ransient causes (Post-operative stress, Pain, Nausea)
- **E** — **E**xogenous hormone administration (Vasopressin, Desmopressin, Oxytocin)

### Detailed Categorization of Causes

| Etiologic Category                    | Specific Pathologies & Clinical Entities                                                                                                                                                                                                                                                                                                                                                                     |
| :------------------------------------ | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Malignancies (Ectopic Production)** | **Small cell lung carcinoma (SCLC)** (accounts for $\approx 75\%$ of tumor-related SIADH), bronchial carcinoid, thymoma, mesothelioma, lymphoma, Ewing sarcoma, gastrointestinal cancers (pancreas, duodenum, stomach), genitourinary cancers (bladder, prostate, ureter, ovary).                                                                                                                            |
| **Central Nervous System Disorders**  | Head trauma (traumatic brain injury, skull fractures), acute ischemic or hemorrhagic stroke, subarachnoid hemorrhage, brain tumors, meningitis (bacterial/viral), encephalitis, brain abscess, hydrocephalus, Guillain-Barré syndrome, Multiple Sclerosis, acute intermittent porphyria, psychosis.                                                                                                          |
| **Pulmonary Disorders**               | Bacterial pneumonia, viral pneumonia, pulmonary tuberculosis, lung abscess, pulmonary aspergillosis, severe bronchial asthma, pneumothorax, positive-pressure mechanical ventilation.                                                                                                                                                                                                                        |
| **Pharmacological Agents**            | **Psychotropics:** SSRIs (fluoxetine, sertraline), TCAs, MAOIs, phenothiazines, haloperidol. <br>**Anticonvulsants:** Carbamazepine, oxcarbazepine, valproate. <br>**Chemotherapeutics:** Cyclophosphamide, vincristine, vinblastine, ifosfamide, cisplatin. <br>**Sulfonylureas:** Chlorpropamide. <br>**Others:** MDMA ("Ecstasy"), opiates, NSAIDs, nicotine, high-dose oxytocin, exogenous desmopressin. |
| **Genetic / Hereditary**              | **Nephrogenic SIAD (NSIAD):** Gain-of-function constitutive activating mutation in $AVPR2$ gene (encoding $V_2$ receptor) or $G_{\alpha s}$ protein leading to persistent water channel activation despite undetectable plasma ADH.                                                                                                                                                                          |
| **Transient / Physiological**         | Post-operative state, severe surgical stress, intense pain, severe nausea, acute emotional stress.                                                                                                                                                                                                                                                                                                           |
## Clinical Features
The clinical presentation of SIADH depends strictly on two factors: the **absolute level of serum sodium** and the **rate of fall of serum sodium**.
### Mild to Moderate Hyponatremia (Serum $Na^+ 120\text{-}130 \text{ mEq/L}$)
- Nonspecific gastrointestinal and systemic complaints: Anorexia, nausea, vomiting, lethargy, generalized muscle weakness, fatigue, headache.
- Neurocognitive impairments: Gait instability, subtle confusion, attention deficits, increased incidence of falls and bone fractures.
### Severe or Acute Hyponatremia (Serum $Na^+ < 120 \text{ mEq/L}$ or Acute Fall $< 48 \text{ hours}$)
- Hypo-osmolality creates an osmotic gradient causing water to shift into brain cells down the osmolal gradient, resulting in **acute cerebral edema** within the rigid cranium.
- Progressive neurological symptoms: Severe disorientation, confusion, delirium, asterixis, stupor, muscle twitches, status epilepticus, coma, and death.
- **Cerebral Herniation:** Tentorial or tonsillar herniation leading to respiratory arrest and fatal brainstem compression.
### Key Clinical Physical Exam Findings
- **Clinical Euvolemia:** Moist mucous membranes, normal skin turgor, normal blood pressure without orthostatic hypotension, normal pulse rate, normal jugular venous pressure (JVP).
- **Absence of Fluid Overload:** No peripheral pedal edema, no sacral edema, no ascites, no pulmonary rales or pleural effusion.
## Diagnostic Criteria & Laboratory Evaluation
To establish a definitive diagnosis of SIADH, formal diagnostic criteria must be satisfied while systematically ruling out alternative causes of hyponatremia.
### Diagnostic Criteria for SIADH
#### Essential (Primary) Diagnostic Criteria
1. **Hypotonic Hyponatremia:** Serum sodium concentration $< 135 \text{ mEq/L}$ and reduced effective plasma osmolality ($< 275 \text{ mOsm/kg}$).
2. **Inappropriately Concentrated Urine:** Urine osmolality $> 100 \text{ mOsm/kg}$ (typically $> 300\text{-}500 \text{ mOsm/kg}$), demonstrating failure to dilute urine despite serum hypo-osmolality.
3. **High Urinary Sodium Excretion:** Spot urine sodium concentration $U_{Na} > 30 \text{ mEq/L}$ (or $> 20\text{-}40 \text{ mmol/L}$) under conditions of normal dietary salt and fluid intake.
4. **Clinical Euvolemia:** Absence of signs of hypovolemia (orthostasis, tachycardia, dry turgor) or hypervolemia (edema, ascites).
5. **Exclusion of Secondary Causes:** Normal thyroid function (euthyroid), normal adrenal function (intact glucocorticoid axis), normal renal function, and no recent diuretic use.

#### Supplemental Diagnostic Criteria

- Low serum uric acid ($< 4 \text{ mg/dL}$) due to hypervolemia-induced suppression of proximal tubular urate reabsorption.
- Low Blood Urea Nitrogen (BUN $< 10 \text{ mg/dL}$), low serum creatinine, low serum albumin due to hemodilution.
- Normal or low plasma renin activity (PRA) and low aldosterone levels.
- Failure to correct hyponatremia following intravenous administration of $0.9\%$ normal saline (infusion of normal saline often worsens hyponatremia in SIADH because the sodium is excreted while water is retained).

---

### Differential Diagnosis of Hyponatremia

The primary clinical challenge is differentiating SIADH from other hyponatremic conditions:

| Clinical Diagnostic Parameter | SIADH (Euvolemic)                          | Cerebral Salt Wasting (CSW)                 | Psychogenic Polydipsia                  | Hypovolemic Hyponatremia (GI/Diuretic)                     | Hypervolemic Hyponatremia (CHF/Cirrhosis)  |
| :---------------------------- | :----------------------------------------- | :------------------------------------------ | :-------------------------------------- | :--------------------------------------------------------- | :----------------------------------------- |
| **ECF Volume Status**         | Euvolemic                                  | Hypovolemic                                 | Euvolemic / Slightly Expanded           | Hypovolemic                                                | Hypervolemic (Edema+)                      |
| **Serum Osmolality**          | Low ($< 275 \text{ mOsm/kg}$)              | Low ($< 275 \text{ mOsm/kg}$)               | Low ($< 275 \text{ mOsm/kg}$)           | Low ($< 275 \text{ mOsm/kg}$)                              | Low ($< 275 \text{ mOsm/kg}$)              |
| **Urine Osmolality**          | High ($> 100\text{-}300 \text{ mOsm/kg}$) | High ($> 300 \text{ mOsm/kg}$)              | Maximally Low ($< 100 \text{ mOsm/kg}$) | High ($> 300\text{-}400 \text{ mOsm/kg}$)                 | High ($> 400 \text{ mOsm/kg}$)             |
| **Urine Sodium ($U_{Na}$)**   | High ($> 30 \text{ mEq/L}$)                | Very High ($> 70\text{-}80 \text{ mEq/L}$) | Low ($< 20 \text{ mEq/L}$)              | Low ($< 20 \text{ mEq/L}$) extrarenal; High ($> 20$) renal | Very Low ($< 10\text{-}20 \text{ mEq/L}$) |
| **Serum Uric Acid**           | Low ($< 4 \text{ mg/dL}$)                  | Low / Normal                                | Normal / Low                            | High (Hyperuricemic)                                       | High / Variable                            |
| **Primary Treatment**         | Fluid Restriction                          | Salt & Volume Repletion (Normal Saline)     | Fluid Restriction                       | Isotonic $0.9\%$ Saline                                    | Salt & Fluid Restriction, Diuretics        |

---

## Management & Treatment

Management of SIADH requires a tailored approach based on symptom severity, chronicity, and underlying etiology.
```mermaid
graph TD
    %% Node Definitions
    A([HYPONATREMIA IN SIADH])
    B{Is Patient Severe / Symptomatic?<br>Seizures, Coma, Severe Confusion}
    
    %% Yes Path
    C[EMERGENCY MANAGEMENT<br><br>• Hypertonic 3% NaCl Infusion<br>• IV Furosemide 20–40 mg<br>• Target: Raise Na+ by 4–6 mEq/L rapidly<br>• Stop hypertonic saline when symptoms resolve]
    
    %% No Path
    D[CHRONIC / ASYMPTOMATIC MANAGEMENT<br><br>• Fluid Restriction 500–1000 mL/day<br>• Calculate U/P Electrolyte Ratio<br>• Second-line Pharmacotherapy:<br>  - Vasopressin Antagonists Tolvaptan<br>  - Demeclocycline<br>  - Oral Urea<br>  - Loop Diuretic + Salt Tablets]
    
    %% Safety & Monitoring Path
    E[CRITICAL SAFETY & MONITORING LIMITS<br><br><b>Rate Limits to Prevent ODS:</b><br>• ≤ 8–10 mEq/L in first 24 hours<br>• ≤ 18 mEq/L in first 48 hours<br><br><b>Mandatory Sodium Monitoring Intervals:</b><br>• Acute phase: Every 1–2 hours during 3% NaCl infusion<br>• Maintenance phase: Every 4–6 hours until stabilized<br>• Vaptan / Chronic phase: Check at hours 0, 6, 24, and 48]

    %% Flow/Connections
    A --> B
    B -- YES --> C
    B -- NO --> D
    C --> E
    D --> E

    %% Pathway Arrow Coloring (0-Indexed Corrected Mapping)
    linkStyle 1 stroke:#ff3333,stroke-width:2px;
    linkStyle 2 stroke:#3385ff,stroke-width:2px;
    linkStyle 3 stroke:#ff3333,stroke-width:2px;
    linkStyle 4 stroke:#3385ff,stroke-width:2px;

    %% Custom Block Styling
    style B fill:#fffdf0,stroke:#d4af37,stroke-width:2px
    style C fill:#fff5f5,stroke:#ff3333,stroke-width:1.5px
    style D fill:#f0f5ff,stroke:#3385ff,stroke-width:1.5px
    style E fill:#fff0f2,stroke:#cc0000,stroke-width:2.5px
    classDef default fill:#fff,stroke:#333,stroke-width:1px;

```

---

### Critical Safety Limits & Complication of Overcorrection

When treating chronic hyponatremia ($> 48 \text{ hours}$ duration), brain cells have already adapted by extruding organic osmolytes (taurine, inositol, glutamate) to reduce intracellular osmolality and normalize brain volume.

#### Rate Limit Rules
- **Maximum Rate of Correction:** Serum sodium MUST NOT rise by more than **$8\text{-}10 \text{ mEq/L}$ in the first 24 hours** and **$\le 18 \text{ mEq/L}$ in the first 48 hours** (optimal safe target is $4\text{-}6 \text{ mEq/L/day}$).

#### Osmotic Demyelination Syndrome (ODS) / Central Pontine Myelinolysis (CPM)
- **Pathophysiology:** Overly rapid correction causes sudden extracellular hypertonicity. Brain astrocytes cannot reaccumulate organic osmolytes quickly enough, leading to rapid water movement out of brain cells, astrocyte apoptosis, disruption of the blood-brain barrier, and demyelination of pontine and extrapontine neurons.
- **Clinical Presentation:** Biphasic course—initial neurological improvement as hyponatremia improves, followed $2\text{-}7 \text{ days}$ later by severe neurological deterioration:
    - Dysarthria, dysphagia, mutism
    - Spastic quadriparesis, pseudobulbar palsy
    - "Locked-in syndrome", coma, death
- **Management of Accidental Overcorrection:** Immediately arrest or re-induce hyponatremia by infusing **Intravenous $5\%$ Dextrose ($D_5W$)** and/or administering desmopressin (**DDAVP** $1\text{-}2 \text{ }\mu\text{g}$ IV) to lower serum sodium back within safe limits.

---

### 1. Emergency Management of Severe Symptomatic SIADH
Indicated for patients presenting with status epilepticus, severe confusion, stupor, coma, or respiratory distress regardless of serum sodium level.
1. **Hypertonic Saline ($3\% \text{ NaCl}$):**
    - Administer hypertonic $3\% \text{ NaCl}$ (contains $513\text{ mEq Na}^+/L$) as a $100 \text{ mL}$ IV bolus over $10\text{-}20 \text{ minutes}$ (can repeat up to two times if seizures persist) or continuous infusion ($0.5\text{-}2 \text{ mL/kg/hr}$)
    - **Goal:** Increase serum sodium acutely by **$4\text{-}6 \text{ mEq/L}$ over $2\text{-}4 \text{ hours}$**, which is sufficient to reduce cerebral edema and terminate seizures.
    - Once acute symptoms resolve, immediately stop hypertonic saline and switch to gradual correction guidelines.
2. **Intravenous Loop Diuretics:**
    - Co-administer **Furosemide** ($20\text{-}40 \text{ mg}$ IV).
    - Loop diuretics block $Na^+-K^+-2Cl^-$ cotransporters in the thick ascending limb of Henle, impairing the renal countercurrent multiplier mechanism, inhibiting urine concentrating ability, increasing electrolyte-free water excretion, and preventing hypertonic saline-induced ECF volume overload.
3. **Monitoring:**
    - Check serum sodium every $2\text{-}4 \text{ hours}$ during active hypertonic saline administration.

---

### 2. Management of Mild to Moderate / Asymptomatic SIADH

1. **Fluid Restriction (First-Line Therapy):**
    - Mainstay of long-term and initial management for asymptomatic or mildly symptomatic SIADH.
    - Restrict total fluid intake (including water, beverages, and intravenous fluids) to **$500\text{-}1000 \text{ mL/day}$** (typically $300\text{-}500 \text{ mL/day}$ below daily urine output).
    - **Urine-to-Plasma Electrolyte Ratio Guide:** $$\text{U/P Ratio} = \frac{\text{Urine } Na^+ + \text{Urine } K^+}{\text{Serum } Na^+}$$
        - Ratio $> 1.0$: Predicts poor response to standard fluid restriction; requires strict restriction $< 500 \text{ mL/day}$ or pharmacological intervention.
        - Ratio $= 1.0$: Restrict fluids to $500\text{-}700 \text{ mL/day}$.
        - Ratio $< 0.5$: Predicts good response to fluid restriction ($< 1000 \text{ mL/day}$).
2. **Treatment of Underlying Cause:**
    - Discontinue suspected offending psychotropic, antiepileptic, or chemotherapeutic drugs.
    - Initiate antimicrobial therapy for pulmonary tuberculosis or pneumonia.
    - Treat underlying malignancies with surgery, chemotherapy, or radiotherapy.

---

### 3. Pharmacological Management for Chronic / Refractory SIADH
When fluid restriction fails, is poorly tolerated, or is ineffective due to a high U/P electrolyte ratio, pharmacological agents are indicated.

| Drug Class & Name                               | Mechanism of Action                                                                             | Clinical Dosage & Route                                                                   | Specific Considerations & Toxicity                                                                                          |
| :---------------------------------------------- | :---------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------- |
| **Vasopressin Antagonists**<br>(Tolvaptan)      | Selective oral V2 receptor competitive antagonist. Promotes aquaresis (free water excretion).   | Initial 15 mg PO once daily; titrate to 30–60 mg PO daily.                                | FDA black-box warning for rapid correction; must initiate in hospital. Risk of hepatotoxicity; limit duration to < 30 days. |
| **Vasopressin Antagonists**<br>(Conivaptan)     | Mixed IV V1a / V2 receptor antagonist.                                                          | Loading dose 20 mg IV over 30 min; then 20–40 mg/day continuous IV infusion for 2–4 days. | Approved for hospitalized patients. Risk of hypotension due to V1a vascular blockade.                                       |
| **Tetracycline Derivative**<br>(Demeclocycline) | Inhibits AC/cAMP cascade in collecting duct principal cells; induces reversible nephrogenic DI. | 150–300 mg PO 3–4 times daily (Total 600–1200 mg/day).                                    | Onset of action is slow (7–14 days). Nephrotoxic; avoid in hepatic cirrhosis due to drug accumulation.                      |
| **Osmotic Solute Load**<br>(Oral Urea)          | Excreted in urine as an osmotically active solute; drives free water excretion.                 | 15–30 g PO twice daily (Total 30–45 g/day).                                               | Highly effective, safe, and cheap. Induces osmotic water diuresis. Unpleasant taste (can mix with flavoring).               |
| **Combined Solute & Loop Diuretic Therapy**     | Furosemide blunts medullary gradient; Salt tablets supply solute load.                          | Furosemide 20 mg PO BD + Sodium Chloride tablets 2–3 g PO TDS.                            | Salt tablets replace urinary salt loss while loop diuretic forces free water excretion.                                     |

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
