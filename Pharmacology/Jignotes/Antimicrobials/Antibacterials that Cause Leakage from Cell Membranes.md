---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 889
---

# Antibacterials that Cause Leakage from Cell Membranes

Antibacterials that act on the [[Cell Membrane#Bacterial Cell Membrane|bacterial cell membrane]] disrupt its structural integrity, leading to the leakage of essential intracellular contents (such as ions and metabolites) and ultimately causing cell death. These agents are characteristically bactericidal. The two major classes of antibacterials in this category are the Polymyxins and the Lipopeptides.

> [!warning] Diagram Alert
> illustration of the mechanisms of action comparing polymyxins disrupting the outer membrane of gram-negative bacteria and daptomycin forming ion channels in the membrane of gram-positive bacteria

### 1. Polymyxins
The main clinically used drugs in this class are [[Polymyxin B]] and [[Colistin]] (also known as Polymyxin E).

*   **Mechanism of Action:** Polymyxins act as cationic detergents. They bind to the negatively charged lipopolysaccharide layer in the outer membrane of Gram-negative bacteria, disrupting the cell membrane permeability. This causes leakage of intracellular contents and ultimately leads to cell death.
*   **Antibacterial Spectrum:** Narrow-spectrum, specifically targeting Gram-negative bacteria. Notable susceptible pathogens include [[Pseudomonas aeruginosa]], [[Acinetobacter Infections|Acinetobacter]], and various members of the Enterobacteriaceae family.
*   **Clinical Uses:**
    *   **Systemic Use:** Generally reserved as salvage therapy for severe, life-threatening infections caused by multidrug-resistant Gram-negative pathogens.
    *   **Topical Use:** Formulated in preparations for superficial infections, such as ophthalmic, otic, and skin ointments.
    *   **Local Irrigation:** Used for bladder irrigation to prevent bacteriuria and bacteremia associated with indwelling urinary catheters.
*   **Adverse Effects:** Systemic use is heavily restricted by severe toxicities:
    *   **Nephrotoxicity:** Highly prevalent and dose-limiting.
    *   **Neurotoxicity:** Can manifest as slurred speech, muscle weakness, and neuromuscular blockade.

*Mnemonic for Polymyxins:* **NEPHRO**
*   **N**arrow spectrum (Gram-negative only)
*   **E**nvelope disrupted
*   **P**olymyxin B & Polymyxin E (Colistin)
*   **H**oles in membrane causing leakage
*   **R**eserved for multidrug-resistant bugs (salvage therapy)
*   **O**totoxic, Nephrotoxic, Neurotoxic

### 2. Lipopeptides
The prototype and most widely used drug in this class is [[Daptomycin]].

*   **Mechanism of Action:** The lipoidal tail of the Daptomycin molecule inserts into the bacterial cell membrane in a calcium-dependent manner. Multiple molecules aggregate to form a pore or channel. This leads to the rapid leakage of intracellular potassium (K+) and other ions, causing rapid membrane depolarization. This halts the synthesis of DNA, RNA, and proteins, leading to cell death without immediate lysis.
*   **Antibacterial Spectrum:** Exclusively active against Gram-positive bacteria. It is highly effective against multidrug-resistant strains, including:
    *   Methicillin-resistant Staphylococcus aureus ([[Staphylococcal infections|MRSA]])
    *   Vancomycin-resistant Staphylococcus aureus (VRSA)
    *   Vancomycin-resistant Enterococci (VRE)
    *   Resistant Streptococci and Corynebacteria
*   **Clinical Uses:**
    *   Complicated skin and soft tissue infections.
    *   Staphylococcal bacteremia and right-sided infective endocarditis.
*   **Crucial Contraindication:**
    *   **[[Pneumonia]]:** Daptomycin should never be used to treat pulmonary infections because it binds to and is completely inactivated by [[pulmonary surfactant]].
*   **Adverse Effects:**
    *   **Myopathy and [[Rhabdomyolysis]]:** Patients require monitoring of creatine phosphokinase levels. Extreme caution is needed if the patient is concurrently taking statins.
    *   **Eosinophilic pneumonia:** Can occur with prolonged use (greater than 2 weeks).

*Mnemonic for Daptomycin:* **DAPTO**
*   **D**epolarizes the membrane (K+ leaks out)
*   **A**ctive against MRSA, VRSA, and VRE
*   **P**neumonia is a strict contraindication (inactivated by surfactant)
*   **T**oxicity includes myopathy/rhabdomyolysis (monitor CPK)
*   **O**nly Gram-positives

### Comparison Summary Table

| Feature | Polymyxins (e.g., Colistin) | Lipopeptides (e.g., Daptomycin) |
| :--- | :--- | :--- |
| **Target Microbes** | Gram-negative bacteria | Gram-positive bacteria |
| **Mechanism of Leakage** | Acts as cationic detergent on lipopolysaccharide layer | Inserts lipoidal tail, forms pores causing K+ efflux |
| **Key Indications** | Salvage therapy for resistant Gram-negatives | MRSA, VRE, Skin and soft tissue infections, [[Infective endocarditis]] |
| **Notable Exclusions** | Poor Gram-positive coverage | Inactivated by pulmonary surfactant (Do NOT use in pneumonia) |
| **Major Toxicities** | Nephrotoxicity, Neurotoxicity | Myopathy, Rhabdomyolysis, Eosinophilic pneumonia |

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
