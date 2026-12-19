---
status: pending
tags: []
subject: Physiology
topic: Excitation And Contraction Of Smooth Muscle
up: 126
---

# Myosin Phosphatase

### Overview of Myosin Phosphatase
Myosin Phosphatase, also widely referred to as Myosin Light Chain Phosphatase (MLCP), is a critical regulatory enzyme in the physiology of Smooth Muscle. Its primary function is to dephosphorylate the regulatory light chain of Myosin II, an action that directly opposes the phosphorylating effects of [[Myosin Light Chain Kinase]] (MLCK). The dynamic balance between MLCK and MLCP activities ultimately dictates the contractile state and vascular tone of Smooth Muscle Cells. 

### Role in Smooth Muscle Relaxation
Normal relaxation of Smooth Muscle is not merely a passive process resulting from the cessation of an action potential; it is an active biochemical event highly dependent on Myosin Phosphatase. 
* **Calcium Extrusion:** When the stimulus ends, Intracellular Calcium is pumped back into the Sarcoplasmic Reticulum (via the SERCA pump) or out of the cell (via the Na+/Ca2+ exchanger and Ca2+-ATPase).
* **MLCK Inactivation:** The drop in Cytosolic Calcium causes the dissociation of the Calcium-Calmodulin complex, thereby inactivating MLCK.
* **Dephosphorylation:** Myosin Phosphatase remains active and removes the phosphate group from the Myosin Light Chain.
* **Detachment:** Dephosphorylated [[Myosin]] experiences a massive decrease in its Myosin ATPase activity, leading to the detachment of the Myosin head from the Actin filament, resulting in [[Excitation-Contraction Coupling#Muscle Relaxation|Muscle Relaxation]].

> [!warning] Diagram Alert
> flow chart demonstrating the steps of smooth muscle relaxation showing the interplay between decreasing intracellular calcium, MLCK inactivation, and MLCP mediated dephosphorylation of myosin

### The Latch-Bridge Mechanism
Myosin Phosphatase plays a vital role in a unique energy-saving state of Smooth Muscle known as the Latch-Bridge Mechanism.
* If Myosin Phosphatase dephosphorylates the Myosin Light Chain *while* the Myosin cross-bridge is still attached to [[Actin]], the detachment rate of the myosin head decreases drastically.
* This creates a "latch" state where the cross-bridges remain intact for a prolonged period, maintaining continuous Muscle Tension (tonic contraction) without the need for repeated ATP hydrolysis.
* This mechanism is essential for sustaining long-term Vascular Tone and sphincter contraction with minimal energy expenditure. 

### Regulation of Myosin Phosphatase: Calcium Sensitization & Desensitization
The activity of Myosin Phosphatase is not constant; it is heavily regulated by various Intracellular Signaling Pathways. Modulating MLCP activity alters the force of muscle contraction *without* changing the actual concentration of Intracellular Calcium.

#### 1. Calcium Sensitization (Inhibition of MLCP)
Calcium Sensitization refers to an increase in the force of [[Smooth Muscle Contraction]] at any given Intracellular Calcium level. This is primarily achieved by inhibiting Myosin Phosphatase.
* **RhoA/Rho-Kinase (ROK) Pathway:** G-protein-coupled receptors (activated by agonists like [[Norepinephrine]], [[Angiotensin|Angiotensin II]], or Endothelin) activate RhoA, which in turn stimulates Rho-kinase (ROK).
* **Direct Inhibition:** ROK phosphorylates the Myosin-Binding Subunit (MBS) of Myosin Phosphatase, directly inhibiting its catalytic activity.
* **Indirect Inhibition:** ROK also phosphorylates and activates CPI-17, a 17-kDa endogenous inhibitor protein that further suppresses Myosin Phosphatase activity.
* **Net Effect:** Because MLCP is inhibited, the baseline activity of MLCK goes unopposed. This shifts the balance toward higher Myosin Light Chain Phosphorylation, resulting in greater contraction without an additional rise in [[Calcium]].

#### 2. Calcium Desensitization (Activation of MLCP)
Calcium Desensitization refers to a decrease in the force of contraction at a given Intracellular Calcium level. This occurs when Myosin Phosphatase is stimulated, promoting Vasodilation and relaxation.
* **Nitric Oxide (NO) / cGMP Pathway:** [[Nitric Oxide]] stimulates Soluble Guanylyl Cyclase to produce cGMP, which activates Protein Kinase G (PKG). PKG phosphorylates and *activates* Myosin Phosphatase.
* **cAMP / PKA Pathway:** Vasodilators that activate Adenylyl Cyclase (e.g., via Beta-2 Adrenergic Receptors) increase [[Adenylyl Cyclase-cAMP System\|cAMP]], activating [[Protein Kinase|Protein Kinase A]] (PKA). PKA can increase MLCP activity either by directly phosphorylating its subunits or by inhibiting the Rho-kinase pathway.
* **Net Effect:** Increased MLCP activity rapidly dephosphorylates myosin, leading to smooth muscle relaxation even if some background calcium remains.

### Summary Table: Myosin Phosphatase Regulation

| Physiological State | Pathway / Mediator | Effect on Myosin Phosphatase (MLCP) | Contractile Consequence | Target Condition / Concept |
| :--- | :--- | :--- | :--- | :--- |
| **Normal Relaxation** | Dropping $Ca^{2+}$ | Constitutively active (unopposed) | Detachment of cross-bridges | Muscle Relaxation |
| **Latch State** | Dephosphorylation during attachment | Active while myosin is bound to actin | Sustained tension, low ATP usage | Vascular Tone |
| **Ca2+ Sensitization** | Rho-Kinase (ROK), CPI-17 | **Inhibited** | Increased contraction at same $Ca^{2+}$ | Vasoconstriction, [[Cardiovascular Diseases\|Hypertension]] |
| **Ca2+ Desensitization** | Nitric Oxide, cGMP/PKG, cAMP/PKA | **Activated** | Decreased contraction at same $Ca^{2+}$ | Vasodilation |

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
