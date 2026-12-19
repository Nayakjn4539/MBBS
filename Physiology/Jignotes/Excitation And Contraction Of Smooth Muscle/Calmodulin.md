---
status: pending
tags: []
subject: Physiology
topic: Excitation And Contraction Of Smooth Muscle
up: 124
---

# Calmodulin

Calmodulin (CaM) is a ubiquitous, highly conserved calcium-binding protein that plays a pivotal role in the [[excitation-contraction coupling]] of smooth muscle. Because smooth muscle cells lack the calcium-binding protein troponin C found in striated muscles, calmodulin serves as the primary intracellular calcium receptor to initiate contraction.

#### **Structure of Calmodulin**
*   **Composition**: It is a polypeptide containing 148 amino acid residues.
*   **Binding Sites**: It possesses four specific calcium-binding domains.
*   **Unique Feature**: Amino acid residue 115 is characteristically trimethylated. 

#### **Mechanism of Action in Smooth Muscle Contraction**
The contraction of smooth muscle is described as **thick filament regulated**, meaning the regulatory changes occur on the [[myosin]] filament rather than the [[actin]] filament. The sequence of events involving calmodulin is as follows:

1.  **Rise in Intracellular Calcium**: A stimulus (electrical, chemical, or mechanical) triggers an influx of calcium ions ($Ca^{2+}$) from the [[extracellular fluid]] or its release from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]]. 
2.  **Calcium-Calmodulin Binding**: When the cytosolic $Ca^{2+}$ concentration rises above $10^{-7}$ M, $Ca^{2+}$ begins to bind to calmodulin. This binding process is completed when the concentration reaches $10^{-4}$ M.
3.  **Formation of the Complex**: The binding of $Ca^{2+}$ alters the conformation of calmodulin, forming an active **calcium-calmodulin complex** ($Ca^{2+}$-CaM).
4.  **Enzyme Activation**: The $Ca^{2+}$-CaM complex binds to and activates a key cytosolic enzyme called **[[myosin light chain kinase]] (MLCK)**.
5.  **Phosphorylation of Myosin**: Activated MLCK uses [[adenosine triphosphate]] (ATP) to phosphorylate the **myosin regulatory light chain** (a 20-kDa subunit of the myosin head).
6.  **Cross-Bridge Formation**: Phosphorylation of the myosin head increases its ATPase activity and allows it to bind to the actin filament. This initiates cross-bridge cycling and results in [[smooth muscle contraction]].

> [!warning] Diagram Alert
> Flowchart showing the sequence of events from calcium entry to the formation of the calcium-calmodulin complex, activation of MLCK, phosphorylation of myosin, and the resulting smooth muscle contraction.

#### **Role in Smooth Muscle Relaxation**
Relaxation in smooth muscle is also an active process that requires the reversal of the calmodulin-mediated pathway:
*   **Calcium Efflux**: $Ca^{2+}$ is pumped back into the sarcoplasmic reticulum via the SERCA pump or expelled from the cell via the $3Na^{+}$-$1Ca^{2+}$ antiporter and sarcolemmal $Ca^{2+}$-ATPase.
*   **Dissociation**: As cytosolic $Ca^{2+}$ levels fall, $Ca^{2+}$ dissociates from calmodulin.
*   **Inactivation of MLCK**: Without the active calcium-calmodulin complex, MLCK becomes inactive.
*   **Dephosphorylation**: An enzyme called **myosin light chain phosphatase (MLCP)** dephosphorylates the myosin regulatory light chain, causing the myosin head to detach from actin and the muscle to relax (unless the muscle enters a latch-bridge state for sustained contraction).

#### **Comparison with Striated Muscle**
| Feature | Smooth Muscle | [[Physiological Anatomy of Skeletal Muscle\|Skeletal Muscle]] / [[Cardiac Muscle]] |
| :--- | :--- | :--- |
| **Calcium Sensor** | Calmodulin | Troponin C |
| **Site of Regulation** | Thick filament (Myosin) | Thin filament (Actin) |
| **Enzymatic Requirement** | Requires phosphorylation by MLCK | Direct conformational shift uncovers binding sites |
| **Speed of Activation** | Slow | Fast |

#### **Other Functions of Calmodulin**
In addition to activating MLCK, the calcium-calmodulin complex is capable of activating several other calmodulin-dependent kinases (CaMKs) and enzymes within the body:
*   **CaMKI and CaMKII**: Involved in synaptic function and neurotransmitter release.
*   **CaMKIII**: Involved in protein synthesis.
*   **Calcineurin**: A phosphatase that inactivates certain $Ca^{2+}$ channels by dephosphorylating them and plays a prominent role in activating [[T lymphocytes]].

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
