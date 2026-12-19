---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacokinetics
up: 14
---

# Drug distribution and Redistribution

### Drug Distribution

Drug distribution is the physiological process by which a drug reversibly leaves the bloodstream and enters the interstitial fluids and intracellular fluids of various tissues. Once a drug is absorbed into the systemic circulation, it must travel to its target site of action to exert a pharmacological effect. 

#### Factors Affecting Drug Distribution
Several drug-related and patient-related factors dictate how extensively a drug will distribute throughout the body:

*   **Lipid Solubility:** Highly lipid-soluble (lipophilic) drugs readily cross cell membranes, crossing the Blood-Brain Barrier and entering tissues, leading to a wider distribution. 
*   **Ionization:** Un-ionized drugs are more lipid-soluble and diffuse across biological membranes more easily than ionized forms.
*   **Tissue Perfusion (Blood Flow):** Highly perfused organs (such as the brain, [[heart]], liver, and kidneys) receive the majority of the drug initially. Less vascular tissues (such as skeletal muscle and adipose tissue) receive the drug later.
*   **Plasma Protein Binding:** 
    *   Drugs bind reversibly to [[plasma proteins]] like [[albumin]] (primarily binds acidic drugs) and alpha-1 acid glycoprotein (primarily binds basic drugs).
    *   Only the unbound (free) fraction of the drug is pharmacologically active and capable of crossing membranes. Highly protein-bound drugs are restricted to the vascular compartment, resulting in limited tissue distribution.
*   **Tissue Binding:** Certain drugs have a high affinity for specific cellular constituents and accumulate in tissues (e.g., tetracycline binds to calcium in bone; [[chloroquine]] accumulates in the liver). 

| Distribution Factor | High Distribution Result | Low Distribution Result |
| :--- | :--- | :--- |
| **Lipid Solubility** | Lipophilic drugs cross membranes easily | Hydrophilic drugs remain in the [[extracellular fluid]] |
| **Protein Binding** | Low plasma protein binding allows tissue entry | High plasma protein binding traps the drug in blood |
| **Molecular Size** | Small molecules cross capillary walls readily | Large molecules (e.g., [[heparin]], large [[Protein\|proteins]]) are confined to plasma |

### Apparent Volume of Distribution (Vd)

The Apparent Volume of Distribution (Vd) is a theoretical pharmacokinetic parameter that relates the total amount of drug in the body to the plasma drug concentration. It does not represent a true anatomical volume but rather the fluid volume that *would be required* to contain the entire drug dose at the same concentration found in the blood.

**Formula:**
> **Vd = Total amount of drug in the body (Dose) / Plasma drug concentration (C)**

**Clinical Significance of Vd:**
1.  **Determining Drug Location:**
    *   **High Vd:** Indicates the drug is extensively distributed to extravascular tissues or sequestered intracellularly.
    *   **Low Vd:** Indicates the drug remains predominantly within the vascular compartment (often due to high protein binding or large molecular size).
2.  **Calculating Loading Dose:** Vd is essential for calculating the loading dose required to rapidly achieve a therapeutic steady-state concentration. 
    *   *Loading Dose = (Vd Ã— Target Plasma Concentration) / Bioavailability*
3.  **Toxicity Management:** Drugs with a very high Vd cannot be effectively removed from the body via hemodialysis because the majority of the drug is locked in the tissues, not in the blood. 

**Mnemonic for Highly Distributed Drugs (High Vd)**
For drugs with a high Vd where dialysis is ineffective, specific antidotes must be used in overdose cases. Remember **BADDOC**:
*   **B** - [[Benzodiazepines]] (Antidote: Flumazenil)
*   **B** - Beta blockers (Antidote: [[Glucagon]])
*   **A** - Amphetamines (Antidote: Ammonium Chloride)
*   **D** - [[Digoxin]] (Antidote: Digibind)
*   **O** - Opioids (Antidote: [[Naloxone]])
*   **O** - Organophosphates (Antidote: [[Atropine]])
*   **C** - [[Calcium channel blockers]] (Antidote: Calcium gluconate)

---

### Drug Redistribution

Redistribution is a unique pharmacokinetic phenomenon characteristic of highly lipid-soluble drugs administered via the intravenous route. It is the primary mechanism responsible for the rapid termination of action of certain drugs, rather than drug metabolism or drug excretion.

#### Mechanism of Redistribution
1.  **Initial Phase (Central Compartment):** Upon intravenous injection, the drug floods the systemic circulation and rapidly distributes to highly perfused organs with high blood flow, notably the brain, heart, kidneys, and liver. This results in a very rapid onset of pharmacological action (e.g., induction of general anesthesia).
2.  **Redistribution Phase (Peripheral Compartment):** As arterial drug levels drop, the drug diffuses back out of the highly perfused organs and is redistributed to bulkier, less perfused tissues such as skeletal muscle and adipose tissue. 
3.  **Termination of Action:** Because the drug leaves the [[central nervous system]], the clinical effect (like unconsciousness) rapidly fades. 

> [!warning] Diagram Alert
> Flowchart illustrating intravenous drug administration first accumulating in the brain causing anesthesia, followed by plasma levels dropping, and the drug redistributing to skeletal muscle and adipose tissue, leading to patient awakening.

#### Clinical Examples
*   **[[Thiopentone sodium]]:** An ultra-short-acting barbiturate. A single IV dose induces anesthesia in seconds, but the patient wakes up within 5-15 minutes because the drug redistributes from the brain to skeletal muscles and fat.
*   **[[Propofol]] and Ketamine:** Intravenous anesthetics that exhibit rapid offset of action largely due to this initial redistribution phase. 
*   **[[Anticonvulsants|Diazepam]]:** Highly lipophilic benzodiazepine that causes rapid sedation but has a short duration of initial action due to rapid redistribution into adipose tissue. 

#### Context-Sensitive Half-Time
While a single dose of a highly lipid-soluble drug wears off quickly due to redistribution, **continuous or repeated administration** saturates the secondary tissue compartments (like adipose tissue). Once these reservoirs are full, the drug cannot redistribute away from the brain. In this context, recovery relies on the much slower process of hepatic drug metabolism and renal elimination, significantly prolonging the drug's duration of action.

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
---
