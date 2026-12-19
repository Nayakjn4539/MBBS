---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 993
---
# Glycopeptide Antibiotics

Glycopeptide Antibiotics are a critical class of antibacterial agents primarily used for treating severe infections caused by multi-drug resistant gram-positive bacteria. The prototype and most commonly utilized drug in this class is [[Vancomycin]].

### Mechanism of Action
*   **Target:** They bind tightly to the D-alanyl-D-alanine (D-Ala-D-Ala) terminus of peptidoglycan precursors.
*   **Action:** This bulky binding physically prevents the transglycosylation and transpeptidation steps required for bacterial cell wall synthesis.
*   **Result:** Disruption of polymerization and cross-linking leads to loss of cell wall integrity and subsequent cell lysis, making these agents **bactericidal** against most susceptible organisms.

> [!warning] Diagram Alert
> Flowchart illustrating the inhibition of peptidoglycan cross-linking by glycopeptides at the D-Ala-D-Ala terminus compared to beta-lactams binding to penicillin-binding proteins

### Spectrum of Activity
Glycopeptide Antibiotics are large, complex molecules that cannot penetrate the outer membrane of gram-negative bacteria. Therefore, their spectrum is strictly limited to:
*   **Gram-positive aerobes:** Methicillin-resistant Staphylococcus aureus ([[Staphylococcal infections|MRSA]]), Methicillin-resistant Staphylococcus epidermidis (MRSE), Streptococcus pneumoniae (including penicillin-resistant strains), and *Enterococcus* spp..
*   **Gram-positive anaerobes:** [[Clostridium difficile]], Corynebacterium jeikeium.

---

### Pharmacokinetics and Pharmacodynamics (PK/PD)
*   **Absorption:** Poorly absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. They must be administered via intravenous infusion for systemic infections. 
    *   *Exception:* Oral Vancomycin is strictly used for localized treatment of Clostridium difficile infection in the colon.
*   **Distribution:** Wide distribution into body tissues, including serous cavities and inflamed meninges. 
*   **Elimination:** Excreted mostly unchanged via [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]]. 
*   **Dosing Adjustments:** Frequency of administration and dosing strictly depend on [[Renal Function Tests|renal function]]. Monitoring of creatinine clearance is mandatory.
*   **Efficacy Predictor:** The best predictor of Vancomycin activity (especially against *S. aureus*) is the AUC/MIC ratio (Area Under the Curve to Minimum Inhibitory Concentration). An AUC/MIC ratio of $\ge$ 400 is associated with treatment success.
*   **Target Trough Levels:** Maintained between 10 to 20 mcg/mL to ensure optimal exposure while minimizing toxicity. For serious infections (e.g., [[Infective Endocarditis|endocarditis]], osteomyelitis, meningitis, MRSA pneumonia), trough levels of 15-20 mcg/mL are targeted.

---

### Adverse Effects & Toxicity

| Adverse Effect | Description / Mechanism | Management / Notes |
| :--- | :--- | :--- |
| **Red Man Syndrome** | An infusion-related reaction characterized by intense flushing, erythema, pruritus, and sometimes [[Postural Hypotension\|hypotension]] and [[tachycardia]]. It is pseudoallergic, caused by direct mast cell degranulation and [[histamine]] release. | Administer the IV infusion slowly (over at least 1-2 hours). Premedicate with antihistamines if necessary. |
| **Nephrotoxicity** | Dose-related kidney damage, leading to rising serum creatinine and azotemia. Risk significantly increases when co-administered with other nephrotoxins (e.g., [[Aminoglycosides]], [[Cyclosporine]]). | Monitor renal function tests and trough levels closely. Adjust dose based on creatinine clearance. |
| **[[Ototoxicity]]** | Damage to the 8th cranial nerve leading to [[tinnitus]] and high-frequency [[hearing loss]], which can be permanent. | Associated with excessively high plasma concentrations (>60-100 mcg/mL). Use cautiously with other ototoxic agents. |
| **[[Thrombophlebitis]]** | [[Inflammation]] of the vein at the infusion site. | Rotate infusion sites and dilute the drug adequately. |

> **Mnemonic for Vancomycin Adverse Effects:** **"N.O.T. RED"**
> **N** - Nephrotoxicity
> **O** - Ototoxicity
> **T** - Thrombophlebitis
> **RED** - Red Man Syndrome

---

### Mechanisms of Resistance
Resistance to glycopeptides is primarily driven by target site alteration:
*   Bacteria alter the peptidoglycan synthesis pathway so that the terminal D-Ala-D-Ala is replaced by **D-Ala-D-Lac** (D-alanyl-D-lactate) or **D-Ala-D-Ser**.
*   This structural change severely reduces the binding affinity of the drug to its target.
*   **Clinical Impact:** Emergence of resistance is highly prevalent in Enterococcus faecium (yielding Vancomycin-Resistant Enterococci, or VRE). While less common, Vancomycin-Intermediate Staphylococcus aureus (VISA) and Vancomycin-Resistant Staphylococcus aureus (VRSA) have also emerged, posing severe clinical challenges.

---

### Key Individual Agents

#### 1. Vancomycin
*   **Origin:** Produced by *Streptococcus orientalis* (formerly *Amycolatopsis orientalis*).
*   **Role:** The gold standard and first-line therapy for MRSA bacteremia, endocarditis, and severe skin/soft tissue infections. 
*   **Oral Formulation:** Exclusively for severe or refractory [[pseudomembranous colitis]] caused by Clostridium difficile.

#### 2. [[Teicoplanin]]
*   A naturally occurring glycopeptide with a similar spectrum to Vancomycin.
*   **Advantages:** Can be administered via intramuscular injection as well as IV. It is associated with a lower incidence of Red Man Syndrome and nephrotoxicity.
*   **Indications:** Used for enterococcal endocarditis (alongside [[Gentamicin]]), MRSA, and osteomyelitis.

#### 3. Lipoglycopeptides
These are newer semi-synthetic derivatives of vancomycin and teicoplanin designed to enhance activity and improve pharmacokinetic profiles.
*   **Telavancin:** 
    *   Exhibits a dual mechanism: inhibits cell wall synthesis and disrupts [[Cell Membrane#Bacterial Cell Membrane|bacterial cell membrane]] potential.
    *   **Cautions:** Higher rates of nephrotoxicity than vancomycin, causes QT prolongation, and is highly teratogenic (contraindicated in pregnancy).
*   **Dalbavancin & Oritavancin:**
    *   Characterized by extremely long half-lives, allowing for convenient once-weekly or single-dose regimens for complicated skin infections.
    *   **Oritavancin Note:** Can interfere with [[cytochrome P450]] metabolism; co-administration requires careful monitoring if the patient is on Warfarin.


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
