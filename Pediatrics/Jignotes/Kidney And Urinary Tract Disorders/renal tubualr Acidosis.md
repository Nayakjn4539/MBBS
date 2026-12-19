---
status: pending
tags: []
subject: Pediatrics
topic: Kidney And Urinary Tract Disorders
up: 372
---
# [[Renal Tubular Acidosis]] (RTA)
Renal Tubular Acidosis represents a group of metabolic disorders characterized by defective renal acidification, leading to a hyperchloremic metabolic acidosis (metabolic acidosis with a normal plasma [[anion gap]] of 8–12 mEq/L). The primary defect lies in the renal tubules—resulting in either reduced proximal tubular reabsorption of bicarbonate, impaired distal secretion of [[Chemical acid-base buffer systems|hydrogen ions]], or both—while the glomerular filtration rate (GFR) remains relatively normal or only mildly impaired. 

---
#### Classification of Renal Tubular Acidosis
RTA is traditionally classified into four pathophysiological types:
##### 1. Distal Renal Tubular Acidosis (Type 1 RTA)
In Type 1 RTA, there is a defective secretion of hydrogen ions in the distal tubule and collecting ducts. The kidneys are unable to excrete ammonium ions adequately, resulting in an inability to lower urine pH below 5.3, even in the presence of severe systemic acidemia. 
*   **Clinical Features**: 
    *   Typically presents after 2 years of age and is more frequent in girls.
    *   Marked by polyuria, polydipsia, and severe growth failure.
    *   Urinary potassium wasting leads to persistent [[hypokalemia]], which can manifest as muscular weakness and flaccid paralysis.
    *   Hypercalciuria and hypocitraturia frequently lead to [[nephrocalcinosis]] and [[urolithiasis]] (kidney stones). Bone disease (e.g., [[Rickets|rickets]]) is often present.
*   **Etiology**: 
    *   **Inherited**: Can be autosomal dominant or recessive. Specific genetic associations include hemolytic anemia (SCL4A1 gene), [[sensorineural hearing loss]] (ATP6V1B1, ATP6V0A4, FOXI1), and dental enamel defects (WDR72).
    *   **Secondary/Acquired**: [[Systemic lupus erythematosus]], [[Sjögren syndrome]], Wilson disease, medullary sponge kidney, [[obstructive uropathy]], and vitamin D intoxication.
*   **Treatment**: 
    *   **Crucial Rule**: Correct hypokalemia *before* attempting to correct the acidosis. 
    *   Alkali replacement using [[sodium bicarbonate]] (1–3 mEq/kg/day) or potassium citrate. Correction of acidosis typically halts potassium loss and produces a striking improvement in physical growth.
##### 2. Proximal Renal Tubular Acidosis (Type 2 RTA)
Type 2 RTA is caused by a reduced renal threshold for bicarbonate reabsorption in the [[proximal convoluted tubule]], leading to significant bicarbonaturia. Because the distal acidification mechanism remains intact, the patient can excrete daily acid loads once the plasma bicarbonate drops below the renal threshold (usually 14–16 mEq/L); hence, the urine pH can eventually drop below 5.3 during severe acidosis.
*   **Clinical Features**: 
    *   Presents with growth retardation, irritability, and anorexia.
    *   Metabolic acidosis is usually less severe than in Type 1.
    *   Nephrocalcinosis and urolithiasis are notably absent (urine calcium is normal).
*   **Etiology**: 
    *   **Isolated**: Extremely rare (e.g., SCL4A4 mutation associated with congenital glaucoma, cataracts, and basal ganglia calcification).
    *   **Fanconi syndrome**: Proximal RTA is most commonly seen as part of this generalized proximal tubular dysfunction, characterized by concomitant aminoaciduria, glucosuria, phosphaturia, and low molecular weight proteinuria. Common causes include cystinosis, Lowe syndrome, [[galactosemia]], [[tyrosinemia type 1]], Wilson disease, heavy metal toxicity (cadmium, lead), and drugs ([[aminoglycosides]], ifosfamide). 
*   **Treatment**: 
    *   Requires massive doses of alkali (5–20 mEq/kg/day) because administered bicarbonate is rapidly excreted in the urine. 
    *   Use of a thiazide diuretic combined with a low sodium diet causes volume contraction, which enhances proximal bicarbonate reabsorption.
    *   If secondary to Fanconi syndrome, phosphate supplements and [[vitamin D]] are required to treat associated rickets.
##### 3. Combined / Mixed RTA (Type 3 RTA)
A rare disorder that shares features of both proximal and distal RTA. 
*   **Etiology**: Inherited as an autosomal recessive trait. Strongly associated with [[osteopetrosis]] and cerebral calcification resulting from carbonic anhydrase II deficiency (CLCN7 or TCIRG1 gene mutations).
##### 4. Hyperkalemic Renal Tubular Acidosis (Type 4 RTA)
Type 4 RTA is defined by distal tubular dysfunction secondary to aldosterone deficiency or aldosterone resistance. Because [[aldosterone]] normally stimulates sodium absorption and potassium/hydrogen ion secretion, its absence leads to [[hyperkalemia]] and metabolic acidosis.
*   **Clinical Features**: 
    *   Patients can form maximally acidic urine (pH < 5.5), indicating the ability to establish an H+ gradient is intact, but the overall rate of ammonium excretion is low.
    *   Hyperkalemia is the hallmark finding, contrasting with the hypokalemia seen in Types 1 and 2.
*   **Etiology**: 
    *   **Aldosterone Deficiency**: Addison disease, [[congenital adrenal hyperplasia]], adrenal necrosis.
    *   **Aldosterone Resistance / Other**: Pseudohypoaldosteronism (Type 1 and 2), chronic renal insufficiency, obstructive uropathy.
    *   **Drug-induced**: Spironolactone, amiloride, ACE inhibitors, NSAIDs, [[heparin]], and calcineurin inhibitors.
---
#### Diagnostic Workup & Differentiation

> [!warning] Diagram Alert
> Flowchart detailing the diagnostic algorithm for differentiating types of Renal Tubular Acidosis based on serum potassium, urine pH, and urine anion gap
```mermaid
graph TD
    A[Child Presenting with Suspected RTA] --> B[1. Patient Symptoms]

    subgraph Symptoms ["1. Patient Symptoms"]
        B --> B1[Growth Failure / Stunting / Failure to Thrive]
        B --> B2[Polyuria & Polydipsia / Excessive Thirst]
        B --> B3[Episodic Muscle Weakness / Flaccid Paralysis]
        B --> B4[Recurrent Vomiting, Dehydration, or Constipation]
    end

    B1 & B2 & B3 & B4 --> C[2. Clinical & Physical Findings]

    subgraph Clinical ["2. Clinical Features & Physical Findings"]
        C --> C1[Growth & Bone Signs:<br/>Short Stature, Rachitic Rosary, Genu Varum/Valgum]
        C --> C2[Neuromuscular Signs:<br/>Hypotonia, Diminished Deep Tendon Reflexes]
        C --> C3[Extrarenal Associations:<br/>Sensorineural Deafness, Dental Enamel Defects, Corneal Crystals]
    end

    C1 & C2 & C3 --> D[3. Initial Investigations]

    subgraph Workup ["3. Investigations & Laboratory Indices"]
        D --> D_Blood[Arterial / Venous Blood Gas:<br/>• Arterial pH < 7.35, Serum HCO3 < 20 mEq/L<br/>• Normal Plasma Anion Gap: 8 - 12 mEq/L<br/>• Hyperchloremia]

        D_Blood --> D_K[Serum Potassium Level]
        D_K --> D_K_Low[Serum K+ Low or Normal<br/>Hypokalemic Acidosis]
        D_K --> D_K_High[Serum K+ Elevated<br/>Hyperkalemic Acidosis]

        D_K_Low --> D_Urine1[Urinary Indices & pH Testing]
        D_K_High --> D_Urine2[Urinary Indices & pH Testing]

        D_Urine1 --> D_Type1_Lab[Distal Pattern Type 1:<br/>• Inability to lower Urine pH < 5.3 during acidosis<br/>• Fractional Excretion HCO3 FE-HCO3 < 5%<br/>• Positive Urine Anion Gap<br/>• Hypercalciuria & Hypocitraturia<br/>• U-B pCO2 Gradient < 10 mmHg]

        D_Urine1 --> D_Type2_Lab[Proximal Pattern Type 2:<br/>• Urine pH < 5.3 when blood HCO3 < 14-16 mEq/L<br/>• Fractional Excretion HCO3 FE-HCO3 > 10-15%<br/>• Positive Urine Anion Gap<br/>• Fanconi Features: Glucosuria, Aminoaciduria, Phosphaturia]

        D_Urine2 --> D_Type4_Lab[Hyperkalemic Pattern Type 4:<br/>• Urine pH < 5.3<br/>• Fractional Excretion HCO3 FE-HCO3: 5 - 10%<br/>• Positive Urine Anion Gap<br/>• Low Urinary Ammonium Excretion]

        D --> D_USG[Abdominal Ultrasonography]
        D_USG --> D_USG_Calc[Medullary Nephrocalcinosis / Urolithiasis Present]
        D_USG --> D_USG_Norm[Normal Renal Parenchyma / No Nephrocalcinosis]
    end

    D_Type1_Lab & D_USG_Calc --> E1[4. Diagnosis: Distal RTA Type 1<br/>Etiology: Primary SLC4A1/ATP6V1B1/ATP6V0A4, Secondary SLE/Sjogren/Toxins]
    D_Type2_Lab & D_USG_Norm --> E2[4. Diagnosis: Proximal RTA Type 2 / Fanconi<br/>Etiology: Isolated SLC4A4, Cystinosis, Tyrosinemia, Lowe Syndrome, Dent Disease]
    D_Type4_Lab & D_USG_Norm --> E3[4. Diagnosis: Hyperkalemic RTA Type 4<br/>Etiology: CAH, Pseudohypoaldosteronism PHA-1/PHA-2, Addison Disease, Obstructive Uropathy]

    subgraph Management ["4. Targeted Treatment & Management"]
        E1 --> Tx1[Distal RTA Management:<br/>• Correct Hypokalemia prior to alkali therapy<br/>• Oral Sodium Bicarbonate / Potassium Citrate 2 - 3 mEq/kg/day<br/>• Alkali resolves acidosis, prevents nephrocalcinosis & heals rickets]
        E2 --> Tx2[Proximal RTA Management:<br/>• High-dose Alkali 10 - 15+ mEq/kg/day NaHCO3 + K-Citrate due to HCO3 wasting<br/>• Oral Phosphate & Calcitriol 1,25-OH2D3 for Rickets<br/>• Specific therapy for underlying metabolic cause e.g., Cysteamine in Cystinosis]
        E3 --> Tx3[Type 4 RTA Management:<br/>• Treat Hyperkalemia & restrict dietary Potassium<br/>• Discontinue K-sparing diuretics / ACE inhibitors<br/>• Fludrocortisone for mineralocorticoid deficiency<br/>• Loop diuretics Furosemide to enhance K+ & H+ excretion]
    end
```
When hyperchloremic metabolic acidosis is identified with normal kidney function, the primary differentiating tests are serum potassium levels, urine pH, and the urine anion gap. A positive urine anion gap (Urinary Na+ + K+ - Cl-) in the face of systemic acidosis points directly toward impaired renal ammonium excretion, confirming a renal etiology.

**Table: Investigations to Differentiate Types of Renal Tubular Acidosis**

| Parameter | Proximal RTA (Type 2) | Classic Distal RTA (Type 1) | Hyperkalemic RTA (Type 4) |
| :--- | :--- | :--- | :--- |
| **Plasma Potassium** | Normal or Low | Normal or Low | High |
| **Urine pH** (during acidosis)| < 5.3 | > 5.3 | < 5.3 |
| **Urine Anion Gap** | Positive | Positive | Positive |
| **Urine Ammonium** | Low | Low | Low |
| **Fractional Bicarbonate Excretion** | > 10–15% | < 5% | > 5–10% |
| **Urine-Blood PCO2 gradient**| > 20 mm Hg | < 10 mm Hg | > 20 mm Hg |
| **Urine Calcium** | Normal | High | Normal or low |
| **Bone Disease** | Common (if Fanconi) | Often present | Absent |
| **Nephrocalcinosis** | Absent | Present | Absent |

---
#### Helpful Mnemonic for RTA Types
To easily remember the defining characteristics of the three main types:
*   **Type 1 (Distal)**: **1**nability to secrete H+ at the **1**ast part of the tubule. Leads to high urine pH and **1** lot of stones (nephrocalcinosis).
*   **Type 2 (Proximal)**: **2** much bicarbonate lost at the start. Linked to Fanconi syndrome (which affects **2** many things: glucose, amino acids, phosphate).
*   **Type 4**: **4**-get Aldosterone. Aldosterone normally dumps K+, so forgetting it means K+ stays high (Hyperkalemia).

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
