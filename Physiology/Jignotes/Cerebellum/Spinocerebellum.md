---
status: pending
tags: []
subject: Physiology
topic: Cerebellum
up: 1283
---

# Spinocerebellum

### Functional Anatomy of the Spinocerebellum
The spinocerebellum (phylogenetically known as the paleocerebellum) is the functional division of the cerebellum primarily responsible for coordinating ongoing movements and motor execution. 

Structurally, it occupies the medial portion of the cerebellum and is composed of two main regions:
*   **Vermis:** The narrow, ridge-like central band located directly down the midline.
*   **Intermediate zone (Paravermis):** The regions of the cerebellar hemispheres located immediately lateral and adjacent to the vermis.

### Topographical Organization
The spinocerebellum contains a highly organized topographical map of the body, allowing it to precisely control different muscle groups:
*   **Axial body parts** (neck, shoulders, trunk, and hips) are represented in the vermis.
*   **Distal body parts** (limbs, hands, fingers, feet, toes, and facial regions) are localized in the intermediate zones.

> [!warning] Diagram Alert
> Topographical representation of the human body mapped onto the vermis and intermediate zones of the spinocerebellum, highlighting axial structures on the midline and distal limbs laterally

### Connections of the Spinocerebellum

#### Afferent Inputs
To perform its role in motor regulation, the spinocerebellum receives two primary types of converging input:
1.  **Proprioceptive input:** It receives continuous sensory feedback from the body (via the [[spinocerebellar tracts]]), providing real-time data regarding current muscle tension, joint positions, and body movement.
2.  **Motor plan copy:** It receives a copy of the intended "motor plan" directly from the motor cortex.

#### Efferent Outputs and Deep Cerebellar Nuclei
Outputs from the spinocerebellum are directed to specific [[deep cerebellar nuclei]], which then project to descending motor pathways:
*   **From the Vermis:** Purkinje cells in the vermis project to the [[fastigial nucleus]]. The fastigial nucleus then projects to brainstem areas (such as the vestibular nuclei and reticular formation) that give rise to **medial descending systems** (e.g., reticulospinal tract and vestibulospinal tract).
*   **From the Intermediate Zone:** Purkinje cells in the paravermal region project to the nucleus interpositus (which consists of the globose nucleus and emboliform nucleus). The nucleus interpositus sends corrective signals to the red nucleus (modulating the [[rubrospinal tract]]) and back to the cerebral motor cortex via relay nuclei in the [[thalamus]].

### Physiological Functions
*   **Comparator Function:** The primary role of the spinocerebellum is to act as a comparator of a servo mechanism. It smooths and coordinates ongoing movements by comparing the intended movement (motor plan) with the actual performance (proprioceptive feedback) and rapidly generating corrective output signals to reduce movement errors.
*   **Motor Execution:** It directly regulates motor execution throughout the entire body.
*   **Control of Axial Muscles & Posture:** The vermal portion of the spinocerebellum heavily influences the control of posture, equilibrium, and the tone of axial and proximal limb muscles.
*   **Control of Distal Muscles:** The paravermal (intermediate) portion is responsible for regulating the execution of skilled, voluntary movements involving the distal limb muscles, such as the intricate movements of the hands and fingers.

### Comparison: Vermis vs. Intermediate Zone

| Feature | Vermis | Intermediate Zone (Paravermis) |
| :--- | :--- | :--- |
| **Anatomy** | Midline band of the cerebellum | Medial portions of the cerebellar hemispheres |
| **Body Representation** | Axial body (neck, trunk, shoulders, hips) | Distal limbs (hands, feet, fingers, toes) and face |
| **Deep Cerebellar Nucleus** | Fastigial nucleus | Nucleus interpositus (globose nucleus & emboliform nucleus) |
| **Descending Motor Pathways** | Medial descending systems (brainstem pathways) | Lateral descending systems (rubrospinal tract, corticospinal tract) |
| **Primary Function** | Control of posture and proximal muscle tone | Coordination of skilled voluntary movements in distal limbs |

**Mnemonic to remember the medial-to-lateral arrangement of the deep cerebellar nuclei and their functional zones:**
"**F**at **G**uys **E**at **D**onuts"
*   **F**astigial nucleus ➔ Medial (Associated with the Vermis of the spinocerebellum)
*   **G**lobose nucleus & **E**mboliform nucleus (Combined as Nucleus interpositus) ➔ Middle (Associated with the Intermediate zone of the spinocerebellum)
*   **D**entate nucleus ➔ Lateral (Associated with the lateral hemispheres / cerebrocerebellum)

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
