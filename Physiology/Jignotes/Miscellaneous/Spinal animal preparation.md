---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1536
---

### Spinal Animal Preparation
A spinal animal is an experimental model (typically a cat) created by making a complete transection of the spinal cord below the medulla. This procedure isolates the spinal cord from the brain and higher centers, allowing researchers to study the independent role of the spinal cord in the regulation of posture, spinal reflexes, and movement.

*   **Ideal Level of Transection (Below C5):** Keeps the phrenic nerve intact, preserving spontaneous respiration via diaphragm activity.
*   **Practical Level of Transection (Mid-thoracic):** More commonly used because it preserves both respiration and cardiovascular activity, making the spinal preparation much easier to maintain.

### Phases of Spinal Preparation
Following the transection, the animal undergoes three distinct clinical phases due to the sudden loss of supraspinal facilitation:

| Phase | Clinical Name | Characteristics |
|---|---|---|
| **Phase 1** | Stage of shock ([[Spinal shock]]) | Sudden loss of all higher center facilitation leads to complete flaccidity, areflexia, and profound loss of [[muscle tone]] below the level of the lesion. |
| **Phase 2** | Stage of recovery | Gradual return of reflex activity. Stretch reflexes and the flexor withdrawal reflex reappear and become hyperactive due to denervation hypersensitivity. |
| **Phase 3** | Stage of failure | Terminal stage where reflexes eventually extinguish. This usually occurs due to secondary systemic complications like [[Sepsis\|septicemia]] or [[uremia]]. |

**Mnemonic:** **S**pinal **R**eflexes **F**ail (**S**hock, **R**ecovery, **F**ailure).

### Experimental Deafferentation via Dorsal Rhizotomy
Dorsal rhizotomy is a surgical procedure where the sensory dorsal roots of the spinal nerves are severed, completely eliminating sensory input to the spinal cord from the affected segments. 

*   **Mechanism of Action:**
    *   It cuts the Ia afferent fibers traveling from the [[muscle spindle]] back to the spinal cord.
    *   This abolishes the [[stretch reflex]] arc by preventing sensory feedback about muscle length from reaching the central nervous system.
    *   It effectively removes the influence of [[gamma motor neurons]], which normally control muscle tone by modulating spindle sensitivity.

> [!warning] Diagram Alert
> Cross-section of the spinal cord illustrating a dorsal rhizotomy, showing the transected dorsal root, intact ventral root, and the disrupted afferent loop from the muscle spindle

### Differentiating Motor Tracts via Deafferentation
Dorsal rhizotomy is an essential experimental tool used to determine which specific motor neurons are targeted by different descending motor pathways. By removing the afferent sensory loop, researchers can observe whether a descending tract acts directly on muscle fibers or indirectly via the sensory spindle loop.

| Descending Pathway | Primary Target | Effect of Dorsal Rhizotomy | Physiological Conclusion |
|---|---|---|---|
| **Reticulospinal tract** | Gamma motor neurons | Influence on muscle tone is **abolished**. | It acts *indirectly* on muscle tone by altering muscle spindle sensitivity. Without intact afferent fibers, this feedback loop is broken, and its effect is lost. |
| **Vestibulospinal tract** | [[Alpha motor neurons]] | Influence on muscle tone is **unaffected**. | It acts *directly* on the alpha motor neurons that innervate the [[extrafusal muscle fibers]]. It does not rely on sensory feedback from the spindle to execute contraction. |

### Post-Recovery Reflexes in the Spinal Animal
Once the spinal animal enters the stage of recovery, the threshold for spinal reflexes steadily drops, leading to hyperactive, exaggerated responses:
*   **Positive supporting reaction (PSR):** Also known as the magnet reaction. When pressure is applied to the sole of the foot and then withdrawn, the limb extends rigidly to resist gravity, transforming into a stiff pillar to support the body.
*   **[[Withdrawal reflex]]:** Becomes extremely hyperactive. A minor noxious stimulus can elicit prolonged withdrawal, often accompanied by marked flexion-extension patterns in the other three limbs.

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
