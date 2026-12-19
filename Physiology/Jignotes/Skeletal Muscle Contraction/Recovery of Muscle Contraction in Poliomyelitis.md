---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Contraction
up: 100
---

# Recovery of Muscle Contraction in Poliomyelitis

#### Pathophysiology of Muscle Paralysis
Poliomyelitis is an inflammatory [[Muscular Dystrophy|myopathy]] characterized primarily by the destruction of lower motor neurons located in the anterior horn of the spinal cord by the [[poliovirus]]. 
*   When these motor neurons are destroyed, their corresponding skeletal muscle fibers lose their innervation.
*   This denervation rapidly leads to early weakness of proximal limb muscles and subsequent flaccid paralysis of the affected skeletal muscles.

#### Mechanism of Recovery: Development of Macromotor Units
While the destroyed nerve fibers cannot regenerate, the body employs a compensatory mechanism to restore function using the surviving neural tissue. 
*   **Collateral Sprouting:** When some, but not all, nerve fibers supplying a specific muscle are destroyed, the remaining intact nerve fibers branch off and sprout new axons. 
*   **Re-innervation:** These newly formed axonal sprouts extend to and re-innervate the paralyzed, orphaned muscle fibers that had lost their original nerve supply.
*   **Formation of Macromotor Units:** Because a single surviving motoneuron takes on the responsibility of innervating its original muscle fibers *plus* the newly acquired orphaned fibers, it creates massively enlarged [[motor units]] known as **macromotor units**. 

> [!warning] Diagram Alert
> Pathophysiology and recovery in poliomyelitis showing normal motor units denervation from destroyed neurons and subsequent collateral sprouting forming macromotor units

#### Functional Consequences
The shift from normal motor units to macromotor units drastically alters the physiologic dynamics of [[Mechanism of Skeletal Muscle Contraction|muscle contraction]]. A single macromotor unit can contain up to **five times the normal number** of muscle fibers per motoneuron. 

*   *The Benefit:* This widespread re-innervation process allows the paralyzed muscles to successfully **regain varying degrees of strength**.
*   *The Trade-off:* Because a single motoneuron now triggers the simultaneous contraction of a massive block of muscle fibers, the individual experiences a **decreased fineness of control** over the muscle. Precise, graded, and delicate motor movements are permanently compromised in exchange for raw force.

#### Comparison of Motor Units Before and After Polio Recovery

| Feature | Normal [[Motor Unit]] | Post-Polio Macromotor Unit |
| :--- | :--- | :--- |
| **Innervation Ratio** | Standard (e.g., 1 nerve fiber to 100 muscle fibers) | Radically increased (up to 5x normal) |
| **Muscle Strength** | Normal baseline | Partially to fully recovered, but reliant on fewer nerves |
| **Fine Motor Control** | High (allows for graded, precise movements) | Markedly decreased (clunky, block-like contractions) |
| **Fatigability** | Distributed evenly across many neurons | Higher risk of fatigue due to overworking surviving neurons |

#### Mnemonic for Post-Polio Muscle Recovery
To remember the process of macromotor unit formation, think of the acronym **MACRO**:
*   **M**otor neurons destroyed by the virus
*   **A**xonal sprouting from the *surviving* nerves
*   **C**ompensatory re-innervation of orphaned fibers
*   **R**ecovery of muscle strength
*   **O**ffset (loss) of fine motor control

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
