---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1036
---

# Subdural Hematoma

A subdural hematoma is an accumulation of blood underneath the dura mater, specifically located in the space between the dura mater and the arachnoid mater. It is a major cause of morbidity and mortality following head injury. 

> [!warning] Diagram Alert
> Cross-section of the skull and meninges showing the tearing of bridging veins and the crescent-shaped accumulation of blood between the dura mater and arachnoid mater

#### Etiopathogenesis
The development of a subdural hematoma is primarily venous in nature, contrasting with arterial bleeds seen in other intracranial hemorrhages. 
*   **Vascular Source:** It is classically caused by the tearing of the bridging veins that cross the surface convexities of the cerebral hemispheres to drain into the dural venous sinuses.
*   **Mechanism of Bleeding:** Because the source is venous, the bleeding is under low pressure and accumulates relatively slowly, expanding the space between the dura and arachnoid. 
*   **Major Risk Factors:**
    *   **Trauma:** It usually arises following blunt trauma to the head. 
    *   **Advanced Age:** There is an increased rate of occurrence in the elderly. Age-related cerebral atrophy causes the brain to shrink away from the skull, which stretches the bridging veins, making them highly susceptible to tearing even with minor or forgotten trauma.

#### Clinical Classification and Morphology
Subdural hematomas are broadly classified based on the timeline of their development and their morphological characteristics.

| Feature | Acute Subdural Hematoma | Chronic Subdural Hematoma |
| :--- | :--- | :--- |
| **Etiology** | Usually follows severe head trauma. | Associated with brain atrophy and minor, often forgotten trauma. |
| **Onset of Symptoms** | Appears relatively soon after injury (though slower than epidural bleeds). | Insidious onset; symptoms may appear weeks to months later. |
| **Gross Composition** | Consists primarily of dark, clotted blood. | Composed of liquefied blood. |
| **Morphologic Hallmarks** | Often locates in the frontoparietal region without significant early compression of the gyri. | The hematoma is separated from the underlying brain by a distinct membrane composed of granulation tissue. |

#### Clinical Features
*   **Neurological Deficits:** Patients typically present with progressive neurologic signs as the hematoma slowly expands and compresses the underlying brain parenchyma.
*   **Signs of Raised ICP:** Because it acts as a space-occupying lesion, it significantly raises intracranial pressure. This can manifest as severe headache, altered pupillary response, abnormal respiratory patterns, [[Papilledema]], and bradycardia. 
*   **Altered Sensorium:** Symptoms can range from mild confusion to decerebrate or decorticate posturing, stupor, and eventually coma.

#### Radiological Diagnosis
*   On a [[Computed Tomographyscan|computed tomography]] (CT scan), a subdural hematoma characteristically appears as a **crescent-shaped lesion** (sickle-shaped) that covers the surface of the brain. 
*   Unlike epidural hematomas, subdural bleeds can cross suture lines but are limited by dural reflections (like the falx cerebri or tentorium cerebelli).

#### Complications
*   **Brain Herniation:** The most feared and lethal complication is the displacement of brain tissue (herniation) due to the severe mass effect and increased intracranial pressure. 
*   **Contraindication for Procedures:** The presence of a suspected subdural hematoma (or any space-occupying lesion with raised intracranial pressure) is an absolute contraindication to performing a [[lumbar puncture]], as the rapid release of pressure from below can precipitate fatal brainstem herniation. 

***

**💡 Mnemonic to remember Subdural Hematoma key facts:**
**"SUB"**
**S** - **S**low bleed (venous) / **S**enior citizens (brain atrophy)
**U** - **U**nder the dura mater (tearing of bridging veins)
**B** - **B**anana/Crescent-shaped on CT scan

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
