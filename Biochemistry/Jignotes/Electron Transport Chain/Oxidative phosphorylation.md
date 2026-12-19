---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 272
---
# Oxidative phosphorylation

### Definition and Overview
Oxidative Phosphorylation is the process by which the free energy released during the transfer of electrons through the Electron Transport Chain (ETC) is conserved and utilized for the synthesis of [[Adenosine Triphosphate]] (ATP) from ADP and inorganic phosphate (Pi). It represents the final and most critical stage of cellular respiration, linking the catabolic oxidation of metabolic fuels (carbohydrates, lipids, proteins) to cellular energy production.

*   **Location:** Occurs strictly within the Inner Mitochondrial Membrane.
*   **Coupling:** It is tightly coupled to biological oxidation; electrons will not flow through the Electron Transport Chain unless ADP is simultaneously phosphorylated to ATP.

> [!warning] Diagram Alert
> chemiosmotic theory of oxidative phosphorylation showing the proton gradient and ATP synthase in the inner mitochondrial membrane

### Mechanism: The Chemiosmotic Theory
Proposed by Peter Mitchell (Nobel Prize, 1978), the [[Chemiosmotic Theory]] provides the accepted mechanism for how electron transport is coupled to ATP synthesis.

**1. Generation of the Proton Gradient**
*   As electrons are transferred sequentially down the Electron Transport Chain from [[NADH]] or FADH2 to Molecular Oxygen, large amounts of free energy are released.
*   This energy is utilized by **Complex I, Complex III, and Complex IV** to pump Protons ($H^+$) from the [[Mitochondria\|Mitochondrial Matrix]] across the Inner Mitochondrial Membrane into the [[Mitochondria|Intermembrane Space]].
*   Since the Inner Mitochondrial Membrane is completely impermeable to protons, they accumulate in the Intermembrane Space.

**2. The Proton-Motive Force**
The pumping of protons creates two distinct gradients across the membrane:
*   **Chemical Gradient (pH gradient):** The intermembrane space becomes more acidic (higher $H^+$ concentration) compared to the matrix.
*   **Electrical Gradient:** The intermembrane space becomes relatively more positive.
*   Together, these form an electrochemical potential known as the Proton-Motive Force, which acts as a temporary battery storing the energy of electron transport.

**3. Dissipation of the Gradient and ATP Synthesis**
*   The protons are driven back into the Mitochondrial Matrix by the Proton-Motive Force.
*   Because the membrane is impermeable, they can only re-enter through a specialized $H^+$ channel provided by [[ATP Synthase]] (Complex V).
*   The flow of protons through this channel releases energy, which drives the catalytic domain of ATP Synthase to phosphorylate ADP into ATP.

### ATP Synthase (Complex V) Structure and Function
ATP Synthase is the molecular motor responsible for synthesizing ATP. It is structurally divided into two major domains:

| Domain | Characteristics | Function |
| :--- | :--- | :--- |
| **$F_0$ Subcomplex** | Hydrophobic, integral membrane protein complex. Consists of a ring of "c" subunits. | Acts as the specific **proton channel** spanning the Inner Mitochondrial Membrane. |
| **$F_1$ Subcomplex** | Hydrophilic, peripheral matrix protein complex. Composed of $\alpha$, $\beta$, $\gamma$, $\delta$, and $\epsilon$ subunits. | Contains the **catalytic site** for ATP synthesis (specifically on the $\beta$ subunits). |

**Rotary Catalysis Mechanism (Boyer's Binding Change Mechanism):**
As protons flow through the $F_0$ pore, it causes the central $\gamma$-stalk to physically rotate. This physical rotation induces cyclic conformational changes in the catalytic $F_1$ domain, cycling through three states:
1.  **Open State:** Binds ADP and Pi.
2.  **Loose State:** Traps the substrates.
3.  **Tight State:** Squeezes ADP and Pi together to form ATP, then returns to the open state to release the newly synthesized ATP.

### P:O Ratio (Energetics)
The P:O ratio refers to the number of molecules of ATP synthesized per pair of electrons transferred to a single oxygen atom ($1/2 O_2$). 

*   **Traditionally taught values:** 3 ATP for NADH, 2 ATP for FADH2.
*   **Current accepted values:** Revised downward based on structural and proton-pumping stoichiometry.

| Electron Donor | Pathway Entry Point | Protons Pumped | Current P:O Ratio | Traditional P:O Ratio |
| :--- | :--- | :--- | :--- | :--- |
| **NADH** | Complex I | 10 $H^+$ | **2.5 ATP** | 3 ATP |
| **FADH2** | Complex II | 6 $H^+$ | **1.5 ATP** | 2 ATP |

*(Note: Approximately 4 protons must flow back through ATP Synthase to generate 1 ATP).*

### Inhibitors vs. Uncouplers
Drugs and toxins can interfere with Oxidative Phosphorylation either by directly inhibiting the ATP synthesizing machinery or by uncoupling it from electron transport.

#### 1. Inhibitors of Oxidative Phosphorylation
These agents directly block the ATP Synthase or the translocases required for the process. Because the processes are coupled, electron transport will also eventually halt.
*   **Oligomycin:** Binds directly to the $F_0$ domain of ATP Synthase, completely blocking the flow of protons. *Mnemonic: **O**ligomycin blocks the **O** in $F_0$.*
*   **Atractyloside:** A plant toxin that inhibits the Adenine Nucleotide Translocase (ATP/ADP antiporter), preventing ADP from entering the matrix and ATP from leaving.

#### 2. Uncouplers
Uncouplers are lipid-soluble compounds that increase the permeability of the Inner Mitochondrial Membrane to protons. They allow protons to "leak" back into the matrix without passing through ATP Synthase.
*   **Effect:** Electron transport proceeds at a highly accelerated rate (increased oxygen consumption), but **no ATP is synthesized**. The energy of the Proton-Motive Force is entirely dissipated as **heat**.

| Type of Uncoupler | Examples and Clinical Context |
| :--- | :--- |
| **Physiological** | **Thermogenin (Uncoupling Protein 1 / UCP-1):** Found naturally in the Brown Adipose Tissue of newborns and hibernating animals. Vital for *Non-shivering Thermogenesis* to protect against cold stress. |

### Mitochondrial Transport Systems for Oxidative Phosphorylation
The process requires continuous import of substrates and export of products across the impermeable Inner Mitochondrial Membrane.
*   **Adenine Nucleotide Translocase:** An antiporter that moves one molecule of ADP into the matrix in exchange for one molecule of ATP moving out to the cytosol.
*   **Phosphate Translocase:** A symporter that carries one molecule of inorganic phosphate ($H_2PO_4^-$) and one $H^+$ into the matrix.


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
