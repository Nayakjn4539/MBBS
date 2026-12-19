---
status: pending
tags: []
subject: Biochemistry
topic: Transport Mechanisms
up: 47
---

# Ion channels and pores

### Overview of Ion Channels and Pores
Both ion channels and pores are specialized transmembrane proteins that facilitate the passive transport of molecules across biological membranes down their concentration gradients without the direct expenditure of metabolic energy. 

*   **Pores**: Typically possess relatively large openings, have complex multi-protein structures, and permit a variety of small and large molecules to traverse the membrane with lower solute specificity.
*   **Ion Channels**: Possess a high degree of solute specificity based on the size and charge of the traversing ion. They do not sequester molecules in transit and allow for extremely rapid transport rates, moving more than $10^7$ ions per second.

### General Characteristics of Ion Channels
*   **Structure:** Composed of specialized integral membrane proteins that span the entire cell membrane.
*   **Selectivity Filter:** Specific amino acid residues line the channel pore to determine ion specificity. Rings of positively charged residues exclude cations and facilitate anions, while negatively charged residues facilitate the flow of specific cations. Some potassium channels, for example, are 100 to 1,000 times more permeable to potassium ions than to sodium ions.
*   **Gradient-dependent Transport:** Allow the rapid flux of [[Normal maintenance fluid and electrolyte requirements|electrolytes]] (such as calcium ions, potassium ions, sodium ions, and chloride ions) strictly down their electrochemical gradient.

### Classification Based on Gating Mechanisms
Ion channels are highly regulated ("gated") and transition between closed, open, or inactivated states based on specific stimuli.

1.  **[[Voltage-Gated Channels]]**
    *   Open and close in response to changes in the [[membrane potential]] (depolarization).
    *   They typically remain closed in the ground state. A voltage difference switches the channel open for less than 25 milliseconds. 
    *   They pass from a closed state, to an open state, to an inactivated state. Once inactivated, they cannot re-open until the membrane undergoes repolarization.
    *   **Structure:** A typical large alpha-subunit contains 4 homologous domains, each with 6 transmembrane segments (24 transmembrane segments total) surrounding a central channel.
    *   *Examples:* Voltage-gated sodium channels and voltage-gated potassium channels essential for nerve impulse propagation.

2.  **Ligand-Gated Channels**
    *   Regulated by the binding of specific extracellular ligands (e.g., neurotransmitters) or intracellular ligands.
    *   *Examples of extracellular regulation:* The acetylcholine receptor at the post-synaptic membrane, which opens upon binding to acetylcholine to allow sodium ion influx, generating an [[action potential]]. 
    *   *Examples of intracellular regulation:* Channels responsive to [[Adenylyl Cyclase-cAMP System\|cAMP]], cGMP, [[Adenosine Triphosphate|ATP]], or inositol 1,4,5-trisphosphate (IP3).

3.  **Mechanically-Gated Channels**
    *   Respond to physical stretching or mechanical stress applied to the cell membrane.

> [!warning] Diagram Alert
> A flowchart illustrating the transition of voltage-gated ion channels from resting (closed), to active (open) during depolarization, and to an inactive state before returning to resting state.

### Pores: The Aquaporins
[[Aquaporins]] (AQPs) are a family of highly selective water channels responsible for controlling the water content of cells.
*   **Structure:** They form tetramers within the cell membrane.
*   **Specificity:** They permit the rapid passive movement of water but strictly exclude the passage of hydronium ions ($H_3O^+$) to maintain the delicate pH gradient across the cell membrane.
*   **Aquaglyceroporins:** A related family that transports water alongside other small neutral molecules like [[glycerol]] and urea.
*   *Key Types in Humans:* 
    *   **AQP1**: Found in [[Red Cells|erythrocytes]] and the proximal tubule; it is reversibly inhibited by mercuric chloride.
    *   **AQP2**: Located in the [[collecting duct]] of the kidney; uniquely under hormonal control by [[antidiuretic hormone]] (ADH). 

### Clinical Applications: Channelopathies
Channelopathies are a group of congenital or acquired disorders resulting from abnormalities in the proteins forming the ion channels or their regulatory subunits.

| Disease | Defective Channel | Key Features & Pathophysiology |
| :--- | :--- | :--- |
| **Liddle's syndrome** | Sodium channels (Renal epithelium) | Genetic mutation leading to excessive sodium reabsorption, water retention, and severe [[Systemic hypertension\|hypertension]]. |
| **Long QT syndrome** | Potassium channels / Sodium channels | Inherited cardiac arrhythmia where repolarization of the ventricle is delayed, resulting in prolonged QT intervals on the electrocardiogram. |
| **[[Cystic fibrosis]]** | Chloride channels (CFTR protein) | Defective chloride transport in the lungs and pancreas, resulting in abnormally thick mucus, respiratory infections, and pancreatic insufficiency. |
| **[[Myasthenia gravis]]** | Ligand-gated channels (Acetylcholine receptor) | Autoantibodies destroy acetylcholine receptors at the neuromuscular junction, leading to profound muscle weakness. |
| **Familial hemiplegic migraine** | [[Ion channels and pores\|Calcium channels]] (Neuronal) | Characterized by severe migraines accompanied by motor weakness. |
| **Hyperkalemic periodic paralysis** | Voltage-gated sodium channels (Skeletal muscle) | Point mutation resulting in increased muscle excitability and contractility. |

> **Mnemonic for CFTR Channel Function:**
> **C**hloride **F**low **T**hickens **R**espiratory secretions (when defective in Cystic Fibrosis). 

### Pharmacological and Toxin Targeting
Ion channels are major targets for venoms, toxins, and therapeutic drugs.

*   **Local anesthetics** (e.g., procaine): Act as blockers on sodium channels and their gating mechanisms, effectively holding the channel in an inactivated state to prevent pain transmission.
*   **[[Calcium channel blockers]]:** Clinically utilized to manage hypertension.
*   **Potassium channel blockers:** Employed in the treatment of [[cardiac arrhythmias]].
*   **Inhibitory Neurotransmitters:** [[Gamma-aminobutyric acid]] (GABA) and [[glycine]] exert their inhibitory effects by opening chloride channels at post-synaptic membranes.
*   **Natural Toxins:** Extremely potent biological toxins such as tetrodotoxin (from pufferfish) and saxitoxin (from marine dinoflagellates) target and completely block voltage-gated sodium channels, halting neuronal signaling. Bungarotoxin targets the acetylcholine receptor to induce paralysis.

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
