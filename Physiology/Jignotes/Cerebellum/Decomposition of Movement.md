---
status: pending
tags: []
subject: Physiology
topic: Cerebellum
up: 1302
---

# Decomposition of Movement

**Definition**
Decomposition of movement is a characteristic clinical sign of cerebellar dysfunction or cerebellar disease. It refers to the inability to perform a fluid, coordinated motor action that involves more than one joint simultaneously. 

**Pathophysiology**
Normally, the cerebellum coordinates the timing and force of multiple muscle groups to produce smooth, continuous actions. When the cerebellum is damaged, this precise coordination is lost. To compensate for the lack of multi-joint coordination, a patient unconsciously dissects or breaks down a complex movement into its simpler, component parts. 

**Clinical Presentation**
*   Instead of a single, smooth sequence, the movement is accomplished in a series of discrete, robot-like steps. 
*   For example, when reaching for an object, the patient might first flex the shoulder, then extend the elbow, and finally reach with the hand, performing the movement at each joint slowly and separately.
*   This is commonly observed during the finger-to-nose test, where the patient is asked to move their arm from a raised position to touch their nose. The patient will perform the movement in staggered steps, often accompanied by an [[intention tremor]] that worsens as the finger approaches the target.

**Relationship to Other Cerebellar Signs**
Decomposition of movement is part of the broader category of [[cerebellar ataxia]] (incoordination of voluntary movements). It frequently co-exists with other classical cerebellar signs:

| Cerebellar Sign | Description |
| :--- | :--- |
| **[[Dysmetria]]** | Inability to judge the distance or range of a movement, resulting in overshooting or undershooting a target. |
| **[[Dysdiadochokinesia]]** | Inability to perform rapid, alternating movements, such as rapidly pronating and supinating the forearm. |
| **Intention tremor** | A tremor that becomes apparent and worsens as the limb approaches a specific target. |
| **Hypotonia** | Diminished muscle tone that often accompanies cerebellar lesions, sometimes presenting with a pendular knee jerk. |

> [!warning] Diagram Alert
> Illustration showing the jagged, step-wise trajectory of a patient's hand reaching for a target due to decomposition of movement, compared to the smooth, curved trajectory of a healthy individual

**Mnemonic**
To remember the clinical features of [[cerebellar lesions]], remember **DANISH**:
*   **D**ysdiadochokinesia / **D**ysmetria / **D**ecomposition of movement
*   **A**taxia
*   **N**ystagmus
*   **I**ntention tremor
*   **S**lurred speech (scanning speech)
*   **H**ypotonia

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
