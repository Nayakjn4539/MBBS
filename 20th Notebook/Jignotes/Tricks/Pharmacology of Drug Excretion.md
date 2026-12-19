---
status: pending
tags: []
subject: 20th Notebook
topic: Tricks
up: 1
Date: 2026-10-26
Time: 18:12
video link:
---
# Pharmacokinetics: Drug Elimination Pathways

## 1. Biophysical Determinants of Drug Elimination

The pathway by which a xenobiotic is cleared from systemic circulation—primarily **renal**, **biliary/fecal**, or **pulmonary**—is dictated by physical chemistry interacting with biological barriers.

```mermaid
graph TD
    Entry["Systemic Drug Molecule"] --> MW["1. Molecular Weight (Size Cutoff)"]
    Entry --> Polarity["2. Polarity & Lipophilicity (log P)"]
    Entry --> Charge["3. Ionization & pKa (pH Partitioning)"]
    Entry --> Binding["4. Protein Binding & Active Transporters"]
    MW ~~~ Polarity
    Polarity ~~~ Charge
    Charge ~~~ Binding
```

### 1.1 Molecular Weight & Size Thresholds
* **Renal Filtration Threshold:** The glomerular filtration barrier freely filters molecules with molecular weight ($MW$) $< 5,000\text{ Da}$. As size approaches that of albumin (~$68,000\text{ Da}$), filtration falls to zero. Small, water-soluble drugs with $MW < 300\text{ Da}$ undergo rapid renal elimination unless reabsorbed.
* **Biliary Cutoff Rule:** Canalicular active transporters in human hepatocytes preferentially transport large, amphipathic molecules with rigid aromatic or steroid frameworks having:

$$MW > 300\text{ to }500\text{ Da}$$

Molecules below this threshold rarely achieve significant biliary excretion.

### 1.2 Lipophilicity vs. Hydrophilicity ($\log P$)
* **Hydrophilic Drugs:** Filtered at the glomerulus, unable to cross the lipophilic apical membrane of renal tubular epithelial cells. They remain trapped in the tubular lumen and are excreted unchanged in the urine (e.g., aminoglycosides).
* **Lipophilic Drugs:** Freely cross lipid bilayers. Although filtered at the glomerulus, they passively diffuse *back* across the tubular epithelium into peritubular capillaries. Lipophilic drugs **cannot** be cleared efficiently by the kidney as intact molecules; they require **hepatic Phase I functionalization** (CYP450) and/or **Phase II conjugation** (e.g., glucuronidation) to attach polar handles before excretion.

### 1.3 Ionization State & The Henderson-Hasselbalch Ion-Trapping Principle
Only the **unionized (uncharged)** fraction of a drug crosses biological membranes. The ionized fraction remains confined to the aqueous compartment.
$$\text{pH} - \text{p}K_a = \log\left(\frac{[\text{Ionized}]}{[\text{Unionized}]}\right) \quad \text{(for weak acids)}$$
$$\text{pH} - \text{p}K_a = \log\left(\frac{[\text{Unionized}]}{[\text{Ionized}]}\right) \quad \text{(for weak bases)}$$
* **Weak Acids (e.g., Aspirin, Phenobarbital; $\text{p}K_a \approx 3.0\text{-}7.4$):**
  * In alkaline urine ($\text{pH} > \text{p}K_a$), the equilibrium shifts to the negatively charged conjugate base ($A^-$).
  * *Clinical Intervention:* Alkalinization of urine with IV Sodium Bicarbonate ($\text{NaHCO}_3$) traps the ionized form within the tubular lumen, preventing passive reabsorption and enhancing renal clearance.
* **Weak Bases (e.g., Amphetamines, Phencyclidine; $\text{p}K_a \approx 8.0\text{-}10.0$):**
  * In acidic urine ($\text{pH} < \text{p}K_a$), the equilibrium shifts to the positively charged conjugate acid ($BH^+$).
  * *Clinical Intervention:* Acidification of urine (historically via $\text{NH}_4\text{Cl}$ or ascorbic acid) traps the base and drives excretion.

### 1.4 Protein Binding vs. Active Secretion
* **Glomerular Filtration:** Dependent entirely on the **unbound (free) fraction** ($f_u$). Highly plasma protein-bound drugs (e.g., Warfarin $> 98\%$ bound to albumin) undergo minimal passive glomerular filtration.
* **Active Tubular Secretion:** Proximal convoluted tubular transporters strip drugs from albumin via high-affinity active transport:
  * **OAT (Organic Anion Transporters):** Clears penicillins, loop/thiazide diuretics, and methotrexate. Inhibited competitively by **Probenecid**.
  * **OCT (Organic Cation Transporters):** Clears metformin, morphine, and cimetidine.

---

## 2. Enterohepatic Circulation (EHC)
Drugs eliminated into the bile as glucuronide conjugates enter the duodenum. Intestinal bacterial flora expressing $\beta$-glucuronidase hydrolyze the conjugate, regenerating the original lipophilic parent drug. This allows passive reabsorption across the intestinal enterocytes back into the portal venous system, establishing a systemic recirculation loop.

> [!Warning] Diagram alert: Flowchart of enterohepatic circulation showing liver conjugation, biliary excretion, intestinal bacterial uncoupling by beta-glucuronidase, and portal reabsorption.

```mermaid
graph TD
    Liver["Hepatocyte Conjugation (Phase II Glucuronidation)"] --> Bile["Biliary Canalicular Export (MRP2 / P-gp)"]
    Bile --> Duodenum["Entry into Intestinal Lumen via Common Bile Duct"]
    Duodenum --> Flora["Intestinal Flora Hydrolysis (Bacterial \beta-glucuronidase)"]
    Flora --> Lipophilic["Regenerated Lipophilic Parent Drug"]
    Lipophilic --> Portal["Transcellular Reabsorption into Portal Vein"]
    Portal --> Liver
    Lipophilic --> Fecal["Non-reabsorbed Fraction Excreted in Feces"]
```

### High-Yield Clinical Consequences of EHC
1. **Prolonged Elimination Half-life ($t_{1/2}$):** Yields secondary plasma concentration peaks and extended therapeutic duration (e.g., Digitoxin, Estrogens, Rifampin).
2. **Antibiotic Drug Interactions:** Co-administration of broad-spectrum oral antibiotics eradicates gut flora, abolishes $\beta$-glucuronidase activity, prevents reabsorption, and causes a precipitate drop in circulating estrogen levels (leading to oral contraceptive failure).
3. **Biliary Sludging & Pseudolithiasis:** High concentrations of insoluble conjugates precipitate with calcium in the gallbladder (classic for Ceftriaxone).

---

## 3. Systematic First-Principles Deduction of Unknown Drug Pathways
In entrance examinations, you do not need to memorize individual pharmacokinetic tables. You can deduce the elimination pathway by testing the drug against five operational rules.
### Rule 1: The Blood-Brain Barrier (CNS Action) Deduction
* **Core Principle:** To treat psychiatric disorders, seizures, insomnia, or pain centrally, a drug must cross the tight junctions of the blood-brain barrier.
* **Deduction:** BBB penetration requires high lipophilicity. Highly lipophilic compounds diffuse out of the renal filtrate back into systemic capillaries. Therefore, **all CNS-active drugs require hepatic clearance**.
* **Prototype Examples:** Phenytoin, Carbamazepine, Valproate, Diazepam, SSRIs, Tricyclic Antidepressants, Haloperidol.
* **The High-Yield Exception:** **Lithium** is an inorganic, elemental monovalent cation ($Li^+$, $MW \approx 7\text{ Da}$). It crosses membranes through sodium channels and transport pathways, has **zero hepatic metabolism**, and is excreted **$100\%$ unchanged by the kidneys** (reabsorbed competitively with sodium in the proximal tubule).

### Rule 2: Administration Route as an Index of Polarity
* **If a drug cannot be absorbed orally (IV/IM only for systemic action):**
  * Inability to cross the gastrointestinal mucosal epithelium indicates high charge density, excessive hydrophilicity, or high molecular weight.
  * That same molecule cannot cross the renal tubular epithelium.
  * **Result:** **Excreted unchanged via glomerular filtration/urine.**
  * *Prototypes:* Aminoglycosides (Gentamicin, Amikacin), Quaternary neuromuscular blockers (Tubocurarine, Vecuronium).
* **Quaternary vs. Tertiary Amine Architecture:**
  * **Quaternary Amines (Permanently charged $N^+$):** Neostigmine, Glycopyrrolate, Ipratropium $\rightarrow$ hydrophilic $\rightarrow$ **Renal elimination**.
  * **Tertiary Amines (Lipophilic, uncharged at physiological pH):** Physostigmine, Atropine $\rightarrow$ crosses membranes $\rightarrow$ **Hepatic metabolism**.
### Rule 3: Intracellular vs. Extracellular Biological Targets
* **Intracellular / Nuclear Receptors $\rightarrow$ Lipophilic $\rightarrow$ Hepatic Metabolism:**
  * Drugs targeting intracellular enzymes or transcription factors must penetrate human cell membranes.
  * *Prototypes:* Corticosteroids, Thyroid hormone, Statins (intracellular HMG-CoA reductase), Macrolides (intracellular 50S ribosomes).
* **Extracellular / Cell-Wall Targets $\rightarrow$ Polar / Charged $\rightarrow$ Renal Elimination:**
  * Drugs acting in the extracellular space do not need lipid solubility.
  * *Prototypes:* $\beta$-lactams (target transpeptidase on bacterial cell walls in extracellular interstitial fluid), Heparin (negatively charged glycosaminoglycan).

### Rule 4: Volume of Distribution ($V_d$) Deduction

$$V_d = \frac{\text{Dose}}{\text{Plasma Concentration } (C_0)}$$

| $V_d$ Value | Compartment Localization | Physical Character | Primary Elimination Route | Prototypes |
| :--- | :--- | :--- | :--- | :--- |
| **Low ($< 5\text{ to }15\text{ L}$)** | Plasma / Extracellular fluid | Polar, charged, or highly protein-bound | **Renal** | Aminoglycosides, Inulin, Heparin |
| **High ($> 40\text{ to }100+\text{ L}$)** | Peripheral tissues / Adipose / Intracellular | Highly lipophilic, uncharged | **Hepatic** | Chloroquine, Amiodarone, Propofol, TCAs |

### Rule 5: Side-Effect Localization Clue
* **Central Adverse Effects (Sedation, ataxia, nightmares, depression):** Indicates high lipophilicity $\rightarrow$ crosses BBB $\rightarrow$ **Hepatic clearance**.
* *Comparison:*
  * **Propranolol:** Lipophilic $\rightarrow$ penetrates CNS (vivid dreams, insomnia) $\rightarrow$ **Hepatic elimination** (no dose adjustment in renal failure).
  * **Atenolol:** Hydrophilic $\rightarrow$ minimal CNS entry $\rightarrow$ **Renal elimination** (requires dose adjustment in renal failure).
  * **1st Gen Antihistamines (Diphenhydramine):** Crosses BBB $\rightarrow$ sedation $\rightarrow$ **Hepatic**.
  * **2nd Gen Antihistamines (Cetirizine, Fexofenadine):** Polar $\rightarrow$ peripherally selective $\rightarrow$ **Substantial renal clearance**.

---

## 4. Master Elimination Heuristic Algorithm

```mermaid
graph TD
    Start["Given Drug Name"] --> Volatile{"Is it a gas or volatile liquid?"}
    Volatile -- "Yes" --> Lung["PULMONARY EXCRETION\n(Nitrous oxide, Desflurane)"]
    Volatile -- "No" --> CNS{"Does it act on CNS or cause sedation?"}
    
    CNS -- "Yes" --> CheckLi{"Is it Lithium?"}
    CheckLi -- "Yes" --> RenalUnchanged["RENAL EXCRETION (UNCHANGED)\n(100% Tubular handling)"]
    CheckLi -- "No" --> Hepatic["HEPATIC METABOLISM\n(Phase I CYP / Phase II Conjugation)"]
    
    CNS -- "No" --> Route{"Is systemic absorption 0% orally?\n(Given IV/IM only due to charge)"}
    Route -- "Yes" --> RenalFilter["RENAL EXCRETION\n(Aminoglycosides, Neuromuscular blockers)"]
    Route -- "No" --> Biliary{"Is it bulky (>500 Da) or\nsecreted into bile?"}
    
    Biliary -- "Yes" --> BileFecal["BILIARY / FECAL EXCRETION\n(Ceftriaxone, Doxycycline, Rifampin)"]
    Biliary -- "No" --> CheckTarget{"Target Site?"}
    CheckTarget -- "Extracellular / Cell Wall" --> RenalFilter
    CheckTarget -- "Intracellular" --> Hepatic
```

---

## 5. High-Yield "Odd-Man-Out" Exceptions

Examiners test class members that diverge from the general family rule to assess understanding of dose adjustments in organ failure.

| Pharmacological Class  | General Class Rule                                                         | The High-Yield Divergent Exception           | Molecular / Physiological Mechanism                                                                         | Clinical Impact                                                         |
| :--------------------- | :------------------------------------------------------------------------- | :------------------------------------------- | :---------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------- |
| **Cephalosporins**     | **Renal** (filtration + secretion)                                         | **Ceftriaxone & Cefoperazone**               | Bulky molecules ($MW > 550\text{ Da}$) actively pumped into bile by canalicular transporters                | **No dose adjustment in renal failure**; risk of biliary sludging       |
| **Tetracyclines**      | **Renal** (filtration)                                                     | **Doxycycline & Minocycline**                | High lipid solubility; excreted via intestinal wall/bile as inactive chelates                               | **Drug of choice for infections in ESRD**; Tetracycline contraindicated |
| **$\beta$-Blockers**   | **Renal** (Atenolol, Sotalol, Nadolol)                                     | **Propranolol, Metoprolol, Carvedilol**      | High lipid solubility ($\log P > 2.5$), high first-pass hepatic extraction                                  | Safe in renal failure; severe accumulation in cirrhosis                 |
| **ACE Inhibitors**     | **Renal** (Enalapril, Ramipril, Lisinopril)                                | **Fosinopril**                               | Contains lipophilic phosphinate moiety; dual balanced compensatory elimination ($50\%$ liver/$50\%$ kidney) | Safe in isolated renal impairment; liver compensates                    |
| **Cardiac Glycosides** | **Renal** (Digoxin, $t_{1/2} \sim 36\text{ h}$)                            | **Digitoxin** ($t_{1/2} \sim 7\text{ days}$) | Lacks one steroid ring -OH group; highly lipophilic, $97\%$ plasma protein-bound, cleared by liver/bile     | Safe in renal failure; marked enterohepatic circulation                 |
| **Statins**            | **Hepatic** (Atorvastatin, Simvastatin)                                    | **Pravastatin**                              | Hydrophilic core; eliminated intact via renal organic anion transporters                                    | Lowest risk of CYP3A4-mediated drug interactions                        |
| **DOACs**              | **Mixed / High Renal** (Dabigatran $\approx 80\%$ renal)                   | **Apixaban**                                 | Lowest renal dependence ($\approx 27\%$ renal); high fecal/biliary clearance                                | Preferred DOAC in severe chronic kidney disease                         |
| **Opioids**            | **Hepatic with toxic renal metabolites** (Morphine $\rightarrow$ M6G, M3G) | **Fentanyl & Buprenorphine**                 | Extreme lipophilicity; Fentanyl metabolized to inactive norfentanyl; Buprenorphine is biliary/fecal         | Preferred opioids for analgesia in renal failure / dialysis             |

---

## 6. Structural & Chemical Nomenclature Suffix Decoder

| Name Suffix / Prefix              | Chemical Moiety Represented                   | Membrane Behavior                                            | Predominant Route                                                                                                                                                                                                                                                                                                                                                                                                             |
| :-------------------------------- | :-------------------------------------------- | :----------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **"-onium" / "-urium"**           | Quaternary ammonium cation ($R_4N^+$)         | Permanently ionized, unable to cross lipid bilayers          | **Renal tubular excretion** (Atracurium, Vecuronium, Ipratropium)^[- These are **cations** (positively charged). Because they are permanently ionized, they cannot diffuse across membranes. They rely heavily on organic cation transporters (OCTs) in the renal tubules to be pumped from the blood into the urine.]                                                                                                        |
| **"-cillin" / "Cef-"**            | $\beta$-lactams with polar carboxylate groups | Ionized at physiological pH; substrates for proximal OAT     | **Renal active tubular secretion** (Amoxicillin, Cefazolin)^[These possess polar carboxylate groups, making them **anions** (negatively charged) at body pH. Instead of using cation pumps, they serve as substrates for Organic Anion Transporters (OATs) in the proximal tubule, which actively secrete them into the urine.]                                                                                               |
| **"-mycin" (Aminoglycosides)**    | Poly-basic aminoglycoside ring                | Polycationic at body pH; excluded from mammalian cells       | **Renal glomerular filtration** (Gentamicin, Amikacin)^[These are large, polycationic molecules. They do not undergo active tubular secretion or significant metabolism. Instead, they rely almost entirely on **glomerular filtration**—the passive, pressurized filtering unit of the kidney. Because they are excluded from entering mammalian cells easily, they stay in the fluid path and pass directly into the urine] |
| **"-azepam" / "-azolam"**         | Benzodiazepine fused ring                     | Non-polar, neutral planar lipophile; readily penetrates CNS  | **Hepatic CYP / Glucuronidation** (Diazepam, Lorazepam)                                                                                                                                                                                                                                                                                                                                                                       |
| **"-statin" (Lipophilic subset)** | Substituted decalin ring mimicking HMG-CoA    | Lipophilic; actively transported into hepatocytes by OATP1B1 | **Hepatic metabolism / Biliary** (Atorvastatin, Rosuvastatin)                                                                                                                                                                                                                                                                                                                                                                 |

---

## 7. High-Yield Active Recall & INI-CET Exam Pearls

### Drill 1: The Azotemic Diabetic Patient
* **Vignette:** A 58-year-old patient with <mark style="background:rgba(205, 244, 105, 0.55)">diabetic nephropathy</mark> ($eGFR = 20\text{ mL/min/1.73 m}^2$) presents with deep vein thrombosis. Which oral anticoagulant requires the least dose modification based on clearance pathways?
* **Deduction:** **Apixaban**. Dabigatran is predominantly renal ($80\%$) and strictly contraindicated at low GFR. Rivaroxaban is $33\%$ direct renal. Apixaban has the lowest renal clearance fraction ($\approx 27\%$) with primary fecal/biliary elimination.

### Drill 2: Neuromuscular Blockade in Organ Failure
* **Vignette:** A patient in multi-organ failure (combined hepatic and renal failure) in the ICU requires neuromuscular blockade. Why is Cisatracurium chosen over Vecuronium or Pancuronium?
* **Deduction:** **Organ-independent clearance (Hofmann elimination).** Cisatracurium breaks down spontaneously at physiological body pH and temperature via non-enzymatic Hofmann degradation into laudanosine, requiring neither renal filtration nor hepatic enzymatic function.

### Drill 3: The Phenytoin Paradox in Nephrotic Syndrome
* **Vignette:** A patient with nephrotic syndrome ($S.\text{ Albumin} = 1.8\text{ g/dL}$) on Phenytoin displays total serum phenytoin levels within the low-normal therapeutic window ($8\text{ }\mu\text{g/mL}$), but develops gross horizontal nystagmus, ataxia, and confusion. Explain the elimination mechanics.
* **Deduction:** Phenytoin is $90\%$ bound to albumin with low intrinsic hepatic clearance (saturable, Michaelis-Menten kinetics). Hypoalbuminemia increases the free (unbound) fraction ($f_u$). Only the unbound fraction crosses the BBB to cause toxicity and is available for hepatic metabolic clearance. Total drug levels appear falsely low/normal, while free active drug levels are in the toxic range. Calculate the corrected concentration using the **Winter-Tozer equation**:

$$\text{Corrected Phenytoin} = \frac{\text{Measured Total Phenytoin}}{(0.2 \times \text{Albumin}) + 0.1}$$

---

### Core Conceptual Summary
Lipophilic / Unionized   --> Crosses Membranes --> Enters Cells/CNS --> Diffuses back in Tubule --> Requires HEPATIC Metabolism
Hydrophilic / Ionized    --> Polar / Charged   --> Excluded from CNS --> Trapped in Urine Filtrate --> Direct RENAL Elimination
High MW (> 300-500 Da)   --> Amphipathic/Bulky --> Substrate for Canalicular Transporters --> BILIARY / FECAL Excretion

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
