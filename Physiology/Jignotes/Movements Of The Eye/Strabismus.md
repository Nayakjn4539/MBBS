---
status: pending
tags: []
subject: Physiology
topic: Movements Of The Eye
up: 1446
---

# Strabismus

### Definition and Etiology
Strabismus is an abnormality in the alignment of the eyes resulting in a deviation of the visual axes. 

*   **Hyperopia-induced:** Prolonged convergence of the visual axes associated with excessive [[accommodation]] (such as when viewing distant objects in uncorrected hyperopia) can eventually lead to strabismus.
*   **Congenital defects:** Congenital abnormalities of the visual tracking mechanisms can cause both strabismus and defective depth perception.

> [!warning] Diagram Alert
> illustration showing the normal alignment of eyes compared to an eye with strabismus

### Types of Strabismus
Based on the direction of the deviation, strabismus is broadly classified into three basic types:

| Type of Strabismus | Description |
| :--- | :--- |
| **Horizontal strabismus** | The affected eye deviates inward or outward along the horizontal plane. |
| **Vertical strabismus** | The affected eye deviates upward or downward along the vertical plane. |
| **Torsional strabismus** | The affected eye is rotated or twisted around its anteroposterior axis. |

> [!warning] Diagram Alert
> basic types of strabismus including horizontal vertical and torsional deviations

### Pathophysiology and Complications
*   **Depth Perception Deficits:** Patients often present with subtle or prominent defects in depth perception due to the inability of the eyes to properly focus on the same point.
*   **Cortical Changes & Functional Blindness:** If a child has uncorrected strabismus, visual input from one eye may dominate. This mechanism mimics experimental models (like covering an infant monkey's eye with a patch for several months), which causes a loss of ocular dominance columns in the visual cortex. 
*   **Amblyopia:** The visual input from the dominant (unaffected) eye spreads to take over all the cortical cells. As a result, the deviated or "weaker" eye becomes functionally blind, leading to [[amblyopia]] (lazy eye). 

### Management and Treatment
The primary goals of treating strabismus are to restore normal alignment, improve [[visual acuity]], and prevent functional blindness. 

**Mnemonic for Strabismus Treatment:** **P-A-S-T-E**
*   **P**risms
*   **A**tropine
*   **S**urgery
*   **T**raining (Eye muscle training)
*   **E**chothiophate iodide

| Modality | Description / Mechanism |
| :--- | :--- |
| **Pharmacological** | • **[[Atropine]]**: A cholinergic muscarinic receptor antagonist administered to the "good" (normal) eye. It blurs vision in the good eye, forcing the individual to use the weaker eye, which helps correct strabismus and amblyopia.<br>• **Miotics**: Agents such as **echothiophate iodide** can be administered directly into the eye. |
| **Optical / Physical** | • **Prism glasses**: Using glasses with prisms bends the light rays sufficiently to compensate for the abnormal position of the eyeball.<br>• **Optometric vision therapy**: Eye muscle training exercises are proven useful for correcting alignment, even in patients older than 17 years. |
| **Surgical Intervention** | • **Muscle surgery**: Can be corrected by the surgical shortening of specific [[extraocular muscles]] to mechanically restore proper eye alignment. |

*Note:* Even with successful anatomical correction via surgery or other means, subtle defects in depth perception may still persist in the patient.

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
