---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1371
---

# Supplementary Motor Area

### Supplementary Motor Area (SMA)

**Location and Topography**
The Supplementary Motor Area (SMA) is a specialized motor control region located primarily on the medial surface of the frontal lobe, wrapping over to the superior lateral surface of the cerebral hemisphere. 
*   **Brodmann Classification:** It constitutes the medial portion of Brodmann area 6 (while the lateral portion of Area 6 is occupied by the premotor cortex).
*   It sits immediately anterior to the [[primary motor cortex]] (Area 4) and superior to the cingulate gyrus.

> [!warning] Diagram Alert
> Sagittal view of the cerebral hemisphere highlighting the medial location of the Supplementary Motor Area (Brodmann area 6) relative to the Primary Motor Cortex and Premotor Area

#### Afferent and Efferent Connections
The SMA operates as a higher-order motor coordination center, relying on widespread cortical and subcortical communication.

| Pathway Type | Major Structures Involved | Function |
| :--- | :--- | :--- |
| **Afferent Inputs (Receives)** | [[Basal ganglia]] (via the ventral anterior nucleus and ventral lateral nucleus of the [[thalamus]]) | Integration of learned motor programs and automatic movement patterns. |
| | [[Prefrontal cortex]] | Receives conscious intent, motivation, and cognitive planning of movement. |
| | [[Primary somatosensory cortex]] | Sensory feedback for real-time motor adjustments. |
| **Efferent Outputs (Sends)** | Primary motor cortex (Area 4) | Directs the execution of the planned motor sequence. |
| | Corticospinal tract | Sends direct descending fibers to the spinal cord to assist in direct motor control. |
| | [[Brainstem reticular formation]] | Postural control via the reticulospinal tracts during movement. |

#### Physiological Functions
The SMA does not directly trigger the contraction of single muscles; instead, it organizes complex patterns and synergies of muscle contractions. 

*   **Programming Sequential Movements:** The SMA is highly active during complex, sequential, and learned motor tasks (e.g., playing the piano, tying shoelaces). Studies measuring cerebral blood flow show significant increases in the SMA when sequential movements are performed.
*   **Bilateral Motor Coordination:** The SMA specializes in movements that require both sides of the body to work together (e.g., using two hands to grasp and manipulate an object). Stimulation often produces bilateral movements rather than the unilateral muscle twitches seen with primary motor cortex stimulation.
*   **Motor Ideation (Mental Rehearsal):** Astonishingly, localized cerebral blood flow and fMRI activity increase in the SMA when an individual *mentally rehearses* a complex motor task without actually executing any physical movement. 
*   **Postural Stabilization:** Anticipatory postural adjustments are planned here to provide a stable background for the distal limbs to perform skilled activities. 

#### Clinical Significance and Lesions
*   **Apraxia:** Lesions in the SMA (due to [[Stroke and Rheumatic Heart Disease|stroke]], tumor, or trauma) typically do not cause severe flaccid paralysis (which occurs in primary motor cortex damage). Instead, patients develop motor apraxia—an inability to perform learned, complex, sequential, or bilateral tasks despite having intact muscle strength and normal sensory function.
*   **Bilateral Coordination Deficits:** Patients may struggle to use both hands synergistically.
*   **Speech Deficits:** Because the SMA projects to language areas (including Broca's area), lesions in the dominant hemisphere's SMA can cause transient mutism or a reduction in spontaneous speech. 

#### Mnemonic for SMA Functions
**SMA** stands for:
*   **S**equential movements
*   **M**ental rehearsal (Ideation)
*   **A**ssociated bilateral coordination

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
