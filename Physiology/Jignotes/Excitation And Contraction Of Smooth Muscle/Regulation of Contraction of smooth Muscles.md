---
status: pending
tags: []
subject: Physiology
topic: Excitation And Contraction Of Smooth Muscle
up: 123
---

### Regulation of Contraction of Smooth Muscles

Smooth muscle contraction is fundamentally different from skeletal muscle and [[cardiac muscle]] contraction. It lacks highly organized sarcomeres and the [[troponin]] complex. Instead, the regulation of [[Mechanism of Skeletal Muscle Contraction|muscle contraction]] in smooth muscle is a **thick filament-regulated mechanism** that relies on the phosphorylation of myosin, governed heavily by intracellular calcium levels and complex intracellular signaling cascades.

#### Core Mechanism of Smooth Muscle Contraction
The primary trigger for contraction is a rise in cytosolic calcium ($Ca^{2+}$). This calcium can enter from the [[extracellular fluid]] (ECF) via voltage-gated calcium channels and ligand-gated calcium channels, or it can be released from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] (SR) via inositol 1,4,5-trisphosphate (IP3) receptors or ryanodine receptors.

1. **Calcium Binding:** Free $Ca^{2+}$ binds to the regulatory protein [[calmodulin]] (CaM) in the myoplasm. 
2. **Complex Formation:** This forms the active calcium-calmodulin complex.
3. **Enzyme Activation:** The complex activates the enzyme [[myosin light chain kinase]] (MLCK).
4. **Phosphorylation:** Active MLCK uses [[adenosine triphosphate]] (ATP) to phosphorylate the regulatory myosin light chain (MLC) on the myosin head.
5. **Cross-Bridge Cycling:** Phosphorylated myosin undergoes a conformational change that allows it to bind to [[actin]], initiating cross-bridge cycling and generating muscle tension.

> [!warning] Diagram Alert
> Flowchart demonstrating the sequence of smooth muscle contraction: Calcium entry -> binding to Calmodulin -> activation of MLCK -> phosphorylation of myosin light chain -> Actin-myosin cross-bridge formation.

> *Mnemonic to remember the sequence of contraction:*
> **C**alcium **C**alls **M**yosin **P**hosphorylation to **A**ct!
> **C**alcium → **C**almodulin → **M**LCK → **P**hosphorylation → **A**ctin binding

#### Mechanism of Smooth Muscle Relaxation
Relaxation is an active process that requires the removal of calcium and the dephosphorylation of myosin.

1. **Calcium Removal:** $Ca^{2+}$ is pumped back into the sarcoplasmic reticulum by the SERCA pump (Sarcoplasmic Endoplasmic Reticulum Calcium ATPase) and extruded into the ECF via the Na+-Ca2+ exchanger and sarcolemmal Ca2+-ATPase.
2. **Dissociation:** The drop in intracellular calcium causes $Ca^{2+}$ to dissociate from calmodulin, rendering MLCK inactive.
3. **Dephosphorylation:** The enzyme myosin light chain phosphatase (MLCP or MP) removes the phosphate group from the myosin light chain.
4. **Detachment:** Dephosphorylated myosin detaches from actin, leading to [[Excitation-Contraction Coupling#Muscle Relaxation|muscle relaxation]].

#### The Latch-Bridge Mechanism (Latch State)
Smooth muscle is capable of maintaining a sustained, highly forceful contraction (such as in sphincters or maintaining vascular tone) with extremely low ATP consumption. 
* During a tonic contraction, cytosolic $Ca^{2+}$ and cross-bridge phosphorylation decline after an initial spike.
* However, the dephosphorylated myosin cross-bridges remain attached to actin for an extended period before detaching. 
* This "latch state" allows the muscle to maintain steady muscle tension while utilizing only a fraction (20-30%) of the energy required by skeletal muscle.

#### Modulation of Calcium Sensitivity
The force of [[smooth muscle contraction]] is not solely dependent on the absolute concentration of intracellular calcium. Various signaling pathways can alter how sensitive the contractile apparatus is to existing calcium levels.

| Mechanism | Functional Effect | Signaling Pathway | Result on Contractile Apparatus |
| :--- | :--- | :--- | :--- |
| **Calcium Sensitization** | **Increases** force of contraction at a given $Ca^{2+}$ level | Activation of the RhoA/Rho kinase (ROK) pathway by agonists (e.g., angiotensin II, [[norepinephrine]]). | ROK phosphorylates and **inhibits** myosin light chain phosphatase (MLCP). Myosin remains phosphorylated longer. |
| **Calcium Desensitization** | **Decreases** force of contraction at a given $Ca^{2+}$ level | Activation of [[cyclic AMP]] (cAMP) or cyclic GMP (cGMP) pathways (e.g., via [[Nitric Oxide]] or $\beta_2$-adrenergic stimulation). | [[Protein Kinase\|Protein Kinase A]] (PKA) or Protein Kinase G (PKG) **activates** MLCP and **inhibits** MLCK. Promotes rapid dephosphorylation and relaxation. |

#### Neural, Hormonal, and Local Control
Unlike skeletal muscle, which relies exclusively on somatic motor neurons, smooth muscle is regulated by multiple inputs.

* **[[Autonomic Nervous System]] Control:** Postganglionic sympathetic nerve fibers and parasympathetic nerve fibers do not form highly structured motor endplates. Instead, they have bulbous enlargements called **varicosities** that release neurotransmitters (e.g., [[acetylcholine]], norepinephrine) diffusely over a sheet of muscle fibers.
* **Single-Unit Smooth Muscle (Visceral):** Found in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], [[uterus]], and [[ureters]]. Cells are connected by abundant **[[gap junctions]]**, allowing them to contract together as a single functional syncytium. They often exhibit spontaneous pacemaker potentials (slow waves).
* **Multi-Unit Smooth Muscle:** Found in the [[iris]], [[ciliary body]], and piloerector muscles. Cells are not electrically coupled and must be stimulated independently by nerve signals, allowing for fine, graded control.
* **Pharmacomechanical Coupling:** Smooth muscle can contract without the generation of [[Action Potential|action potentials]]. Hormones (e.g., [[Antidiuretic Hormone|vasopressin]], endothelin) or local factors can bind to [[G-protein coupled receptors]] on the [[sarcolemma]], activating phospholipase C (PLC) to produce inositol 1,4,5-trisphosphate (IP3). IP3 directly triggers calcium release from the SR, causing contraction while the [[membrane potential]] remains relatively unchanged.

> [!warning] Diagram Alert
> Schematic of Pharmacomechanical coupling showing a hormone binding to a GPCR, activating PLC, converting PIP2 to IP3, and triggering calcium release from the sarcoplasmic reticulum.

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
