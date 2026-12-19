---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Excitation
up: 115
---

# Release of Calcium Ions by Sarcoplasmic Reticulum

The release of calcium ions from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] is the critical linking step in [[excitation-contraction coupling]], bridging the electrical [[action potential]] on the muscle surface to the mechanical contraction of the myofibrils.

#### The T Tubule-Sarcoplasmic Reticulum System
To ensure that an action potential reaches the deep interior of a large skeletal muscle fiber, the muscle utilizes a specialized transverse tubular system. 
*   **[[Transverse tubules]] (T tubules):** These are internal extensions of the [[cell membrane]] (sarcolemma) that penetrate all the way through the muscle fiber from one side to the other. Because they communicate directly with the outside of the cell, their lumens are filled with [[extracellular fluid]].
*   **Sarcoplasmic reticulum (SR):** An extensive intracellular network of tubules surrounding the myofibrils. The portions of the SR immediately adjacent to the T tubules are enlarged and known as terminal cisternae. 

> [!warning] Diagram Alert
> structural relationship at the muscle triad showing a central T tubule flanked by two terminal cisternae of the sarcoplasmic reticulum

#### Mechanism of Calcium Release (Electromechanical Coupling)
Unlike cardiac muscle, which relies on calcium-induced calcium release, skeletal muscle utilizes a direct, physical coupling mechanism to release stored calcium.

1.  **Action Potential Propagation:** The action potential spreads along the [[sarcolemma]] and dives deep into the muscle fiber along the membranes of the T tubules.
2.  **Voltage Sensing:** The T tubule membrane contains specialized voltage-gated calcium channels called dihydropyridine receptors (DHPRs). In skeletal muscle, the DHPR primarily serves as a voltage sensor rather than a primary channel for extracellular calcium influx.
3.  **Physical Interaction:** The DHPR is physically linked to the ryanodine receptor (RyR), which acts as a calcium release channel embedded in the membrane of the terminal cisternae of the sarcoplasmic reticulum.
4.  **Channel Opening:** When the action potential depolarizes the T tubule, the DHPR undergoes a conformational change. This physical movement directly pulls open the RyR channel.
5.  **Calcium Efflux:** Opening the RyR allows massive quantities of calcium ions to rapidly diffuse out of the sarcoplasmic reticulum and into the sarcoplasm (cytosol) bathing the myofibrils.

#### The "Calcium Pulse"
*   **Resting State:** The normal resting concentration of cytosolic calcium is less than $10^{-7}$ molar, which is insufficient to elicit a contraction. At rest, the troponin-tropomyosin complex keeps the actin filaments inhibited.
*   **Excited State:** Full excitation of the T tubule-SR system increases the cytosolic calcium concentration to as high as $2 \times 10^{-4}$ molar (a 500-fold increase). This is about 10 times the level required to cause maximum [[Mechanism of Skeletal Muscle Contraction|muscle contraction]]. 
*   **Duration:** In a typical skeletal muscle fiber, this total calcium pulse lasts for about 1/20 of a second before the ions are cleared. For a sustained contraction (tetanus), a continuous series of repetitive action potentials must be initiated.

#### Calcium Re-uptake and Relaxation
For the muscle to relax, the calcium ions must be rapidly removed from the sarcoplasm.
*   **SERCA Pump:** The sarcoplasmic endoplasmic reticulum calcium ATPase (SERCA) is an active transport pump located on the longitudinal walls of the sarcoplasmic reticulum.
*   **Active Transport:** SERCA constantly utilizes [[Adenosine Triphosphate|ATP]] to pump calcium ions back into the SR against their concentration gradient. 
*   **Intracellular Storage:** Once inside the SR, calcium binds heavily to a highly capacity calcium-binding protein called calsequestrin, effectively storing it for the next action potential.

### Summary of Key Proteins in Calcium Handling

| Protein | Location | Primary Function |
| :--- | :--- | :--- |
| **Dihydropyridine receptor (DHPR)** | T tubule membrane | Acts as a voltage sensor; physically opens the RyR upon membrane depolarization. |
| **Ryanodine receptor (RyR)** | Terminal cisternae (SR) | Ligand-gated calcium release channel; releases Ca2+ into the sarcoplasm when mechanically pulled by DHPR. |
| **SERCA** | Sarcoplasmic reticulum | Uses ATP to actively pump Ca2+ out of the sarcoplasm back into the SR to initiate muscle relaxation. |
| **Calsequestrin** | Inside the Sarcoplasmic reticulum | Binds and stores large quantities of Ca2+ within the terminal cisternae. |

#### Clinical Application: Malignant Hyperthermia
[[Malignant hyperthermia]] is a life-threatening autosomal dominant genetic disorder of [[calcium homeostasis]] in skeletal muscle.
*   **Pathophysiology:** It is caused by a mutation in the ryanodine receptor (RYR1). 
*   **Triggers:** Exposure to certain general anesthetics (like [[halothane]] or General Anaesthetics) or the muscle relaxant succinylcholine.
*   **Mechanism:** The trigger causes the defective RyR to open uncontrollably, leading to massive, unregulated release of calcium ions from the sarcoplasmic reticulum. 
*   **Symptoms:** Uncontrolled muscle rigidity, excessive heat production ([[hyperthermia]]), [[tachycardia]], hyperventilation, and cellular [[acidosis]]. 
*   **Treatment:** Rapid administration of dantrolene, a muscle relaxant that blocks the ryanodine receptor and halts the release of calcium. 

> **Mnemonic for Malignant Hyperthermia Presentation:**
> **H-A-L-T**
> **H**eat (Severe hyperthermia)
> **A**rrhythmias / **A**cidosis
> **L**ethal rigidity (Muscle spasms)
> **T**achycardia / **T**achypnea (Treat with Dantrolene)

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
