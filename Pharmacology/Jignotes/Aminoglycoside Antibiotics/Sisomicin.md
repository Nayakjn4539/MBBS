---
status: pending
tags: []
subject: Pharmacology
topic: Aminoglycoside Antibiotics
up: 983
---

# Sisomicin

*Please note: The provided sources only list Sisomicin in the index and do not contain specific pharmacological details about this individual drug. To independently verify specific doses or unique traits of Sisomicin, outside resources must be consulted. The following notes cover the general pharmacology of Aminoglycoside Antibiotics, the class to which it belongs, as detailed in the sources.*

### **Aminoglycoside Antibiotics: General Pharmacology**

Aminoglycoside Antibiotics are a class of potent, bactericidal antibiotics primarily used to treat serious infections caused by aerobic gram-negative bacteria. 

#### **Mechanism of Action**
*   **Protein Synthesis Inhibition:** Aminoglycosides are bactericidal agents that irreversibly bind to the 30S ribosomal subunit of bacteria, interfering with protein synthesis and leading to bacterial cell death.
*   **Concentration-Dependent Killing:** Their inhibitory effect and rate of bacterial killing depend on the ratio of the peak concentration to the Minimum Inhibitory Concentration (MIC). A higher peak concentration leads to more rapid and extensive microbial kill.
*   **Post-Antibiotic Effect (PAE):** They exert a persistent suppressive effect on bacterial growth even after the plasma drug concentration falls below the MIC. This pharmacodynamic property allows for high-dose, extended-interval administration (e.g., once daily dosing).

> [!warning] Diagram Alert
> Mechanism of action of Aminoglycosides binding to the 30S ribosomal subunit and blocking protein synthesis

#### **Antimicrobial Spectrum**
*   **Primary Target:** Highly effective against aerobic gram-negative bacilli (e.g., *Pseudomonas*, *E. coli*, *Proteus*, *Klebsiella*).
*   **Synergistic Use:** Often combined with a cell-wall active agent (like a β-lactam or vancomycin) for severe gram-positive infections, such as enterococcal endocarditis or staphylococcal bacteremia.

#### **Pharmacokinetics (ADME)**
| Parameter | Description |
| :--- | :--- |
| **Absorption** | Very poor oral absorption (<1%). They are administered via the oral route *only* for local gastrointestinal effects (e.g., bowel decontamination or intestinal parasites). They must be given parenterally (IM or IV) for systemic infections. |
| **Distribution** | Distribute well into extracellular fluids but have poor penetration into the [[cerebrospinal fluid]] (CSF) and brain. |
| **Elimination** | Excreted almost entirely unchanged by the kidneys via [[renal anatomy and Physiology#Glomerular Filtration\|glomerular filtration]]. |
| **Dosing Consideration**| Dosages must be strictly adjusted in patients with renal insufficiency or impaired renal function to prevent toxicity. |

#### **Adverse Effects & Toxicity**
Aminoglycosides have a narrow therapeutic index and share three major, clinically significant class toxicities.

**Mnemonic:** Remember the **"NNO"** of Aminoglycosides to recall their major toxicities:
*   **N** - **Nephrotoxicity**: Dose-related kidney damage that is generally reversible. Toxicity risk is enhanced when combined with other nephrotoxic drugs (e.g., vancomycin, cyclosporine, amphotericin B).
*   **N** - **Neuromuscular Blockade**: Can reduce acetylcholine release from prejunctional nerve endings (by competing with calcium), potentiating the effects of competitive neuromuscular blockers. This manifests as respiratory depression or prolonged apnea; it is partially reversible with calcium salts or neostigmine.
*   **O** - **[[Ototoxicity]]**: Can cause severe, concentration-dependent, and often *permanent* damage to the inner ear, affecting both the cochlea (hearing loss/deafness) and the vestibular system (vertigo/balance issues).

#### **Resistance Mechanisms**
Bacterial resistance to aminoglycosides primarily develops via three pathways:
1.  **Enzymatic Inactivation:** Production of plasmid-mediated aminoglycoside-modifying enzymes (e.g., acetylases, adenylases, and phosphorylases) that structurally alter and inactivate the drug.
2.  **Decreased Accumulation:** Impaired transport or accumulation of the drug at the intracellular target site (the ribosome).
3.  **Target Alteration:** Mutation or alteration of the 30S ribosomal target site.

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
