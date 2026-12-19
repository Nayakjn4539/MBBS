---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1035
---

# Epidural Hematoma

### Definition
An epidural hematoma (also known as an extradural hematoma) is a traumatic accumulation of blood in the potential space between the dura mater and the inner surface of the skull. 

### Aetiopathogenesis
The development of an epidural hematoma is characteristically linked to traumatic head injuries. 
*   **Vessel Involved:** It most commonly results from the rupture of the middle meningeal artery.
*   **Associated Injury:** This arterial rupture is classically caused by a skull fracture involving the temporal bone.
*   **Mechanism of Expansion:** Because the accumulating blood is arterial in origin, it bleeds under high pressure. This rapid expansion forcibly separates and peels the dura mater away from the inner table of the skull, compressing the underlying brain parenchyma.

> [!warning] Diagram Alert
> cross section of the skull and brain showing arterial blood from a ruptured middle meningeal artery accumulating between the skull and dura mater, creating a biconvex or lens-shaped mass compressing the underlying brain tissue

### Clinical Features
The clinical presentation is highly characteristic and follows a specific chronological pattern:
1.  **Initial Trauma:** The patient sustains blunt force trauma leading to a temporal bone fracture.
2.  **Lucid Interval:** A classic hallmark where the patient may experience a temporary period of normal consciousness and apparent recovery immediately following the head injury. 
3.  **Neurological Decline:** As the hematoma expands rapidly, the patient develops a progressive loss of consciousness and worsening neurologic signs due to increasing intracranial pressure.

*Mnemonic for Epidural Hematoma:* **EPIDURAL**
*   **E**xtra-dural space (between skull and dura)
*   **P**arietal / temporal bone fracture
*   **I**nterval is **L**ucid
*   **D**ura is compressed
*   **U**nderlying gyri flattened
*   **R**uptured middle meningeal artery
*   **A**rterial bleed
*   **L**ens-shaped on CT scan

### Morphological and Radiological Findings
*   **Macroscopic / Gross Pathology:** The hematoma rapidly expands, causing severe compression of the dura mater and marked flattening of the underlying cerebral gyri. 
*   **Radiology:** On a [[Computed Tomographyscan|CT scan]], an epidural hematoma classically presents as a **lens-shaped** (biconvex) hyperdense lesion. The biconvex shape occurs because the expanding blood is structurally limited by the tight dural attachments at the cranial sutures.

### Complications
*   **Brain Herniation:** If the hematoma is not surgically drained early, the rapidly increasing mass effect and intracranial pressure will lead to brain herniation, which is a lethal complication. 

---

### Comparative Feature: Epidural vs. Subdural Hematoma
To excel in exams, it is crucial to differentiate an epidural hematoma from a [[subdural hematoma]].

| Feature | Epidural Hematoma | Subdural Hematoma |
| :--- | :--- | :--- |
| **Location** | Between skull and dura mater | Underneath the dura (between dura mater and arachnoid) |
| **Vessel Ruptured** | Middle meningeal artery (Arterial) | Bridging veins (Venous) |
| **Common Etiology** | Temporal bone fracture | Trauma, often exacerbated by age-related cerebral atrophy |
| **CT Scan Appearance**| Lens-shaped (Biconvex) lesion | Crescent-shaped lesion |
| **Clinical Presentation**| Lucid interval followed by rapid decline | Progressive neurologic signs (slower onset) |
| **Lethal Complication**| Brain herniation | Brain herniation |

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
