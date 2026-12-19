---
status: pending
tags: []
subject: Physiology
topic: Sensory Abnormalities
up: 1209
---

# Dissociated Anesthesia

**Definition**
Dissociated anesthesia is a specific type of sensory abnormality characterized by the loss of pain and temperature sensation with the complete preservation of touch sensation (tactile sensibility). 

**Pathophysiology & Physiological Basis**
The physiological basis for this condition lies in the distinct anatomical separation of different sensory tracts within the spinal cord:
*   **Affected Pathway:** The fibers of the [[anterolateral system]] (which carry pain and temperature) cross the midline to the opposite side of the spinal cord near the central canal. Diseases that damage the spinal cord grey matter surrounding the central canal selectively disrupt these crossing fibers. 
*   **Preserved Pathway:** The fibers of the dorsal column pathway (which carry fine touch, pressure, and proprioception) ascend vertically in the extreme periphery (posterior aspect) of the spinal cord. Because they are located far from the central canal, they are entirely spared from central disease processes.

> [!warning] Diagram Alert
> Cross-section of the spinal cord showing a central lesion expanding around the central canal, disrupting the crossing spinothalamic fibers but sparing the peripheral dorsal columns

**Sensory Profile in Dissociated Anesthesia**

| Sensory Modality | Associated Tract/Pathway | Status in Patient |
| :--- | :--- | :--- |
| **Pain** | Anterolateral system | **Lost** |
| **Temperature sensation** | Anterolateral system | **Lost** |
| **Tactile sensibility (Touch)** | Dorsal column pathway | **Preserved** |
| **Proprioception** | Dorsal column pathway | **Preserved** |

**Common Causes**
Any disease process that specifically damages the central aspect of the spinal cord or specific brainstem pathways can cause this phenomenon. The most notable causes include:
1.  **[[Syringomyelia]]:** The classic cause, where a fluid-filled cyst (syrinx) forms within the spinal cord, expanding outward from the central canal and destroying the crossing fibers first.
2.  **Intramedullary tumors:** Tumors growing within the inner substance of the spinal cord.
3.  **Brainstem lesions:** Specifically conditions like syringobulbia.
4.  **Thrombosis of the posterior inferior cerebellar artery:** Such as in Lateral Medullary Syndrome, affecting specific sensory tracts while sparing others.

> **Mnemonic to remember the Causes:** 
> **S-I-B-T** (**S**ensory **I**mpairment **B**rings **T**rouble)
> *   **S**yringomyelia
> *   **I**ntramedullary tumors
> *   **B**rainstem lesions
> *   **T**hrombosis of posterior inferior cerebellar artery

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
