---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 395
---

# Patent Foramen Ovale

### Patent Foramen Ovale (PFO)

**Definition**
A patent foramen ovale (PFO) is a type of [[congenital heart disease]] characterized by an incompletely closed foramen ovale after birth. While it is anatomically related to an atrial septal defect, a PFO specifically refers to the failure of the septal tissue to fuse and seal the embryonic opening between the right and left atria. 

#### Pathophysiology and Hemodynamics
Normally, the foramen ovale allows oxygenated blood from the placenta to bypass the fetal lungs. After birth, the pressure in the left atrium increases, forcing the flap of the foramen ovale closed. In cases of a patent foramen ovale, this closure is incomplete. 

Depending on the pressure dynamics between the cardiac chambers, a PFO can act as a gateway for abnormal blood flow:
*   **Left-to-Right Shunt:** Under normal physiological resting conditions, if shunting occurs, it typically flows from the higher-pressure left atrium to the lower-pressure right atrium. 
*   **Transient Right-to-Left Shunt:** Conditions that increase right-sided cardiac pressures (e.g., coughing, straining, pulmonary hypertension) can temporarily reverse the pressure gradient, pushing blood from the right atrium into the left atrium.

#### Clinical Significance: Paradoxical Embolism
The most critical pathological consequence of a patent foramen ovale is the risk of a paradoxical embolism. 

1.  **Origin of Embolus:** A thrombus forms in the venous circulation (e.g., deep vein thrombosis in the lower extremities).
2.  **Bypassing the Lungs:** Instead of travelling to the lungs to cause a [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]], the embolus travels through the [[Duplex doppler ultrasound#Venous System|venous system]] to the right side of the heart. Due to the right-to-left shunt created by the patent foramen ovale, the embolus crosses directly into the left side of the heart. 
3.  **Systemic Blockage:** The embolus is ejected into the systemic arteries, where it can lodge and block blood flow to vital organs, causing conditions such as a cerebral infarction (stroke) or renal infarction.

> [!warning] Diagram Alert
> Flowchart illustrating the path of a venous embolus originating in the deep veins of the leg, traveling up the inferior vena cava, crossing the patent foramen ovale from the right atrium to the left atrium, and lodging in the cerebral arterial circulation.

#### Comparative Hemodynamics of Emboli

| Feature | Typical Venous Embolism | Paradoxical Embolism (via PFO) |
| :--- | :--- | :--- |
| **Origin** | Venous circulation | Venous circulation |
| **Path of Travel** | Right heart â†’ Pulmonary artery | Right heart â†’ **Patent foramen ovale** â†’ Left heart |
| **Primary End-Organ Damage**| Lungs (Pulmonary infarct/embolism) | Brain, kidneys, spleen, or extremities |
| **Required Cardiac Defect** | None | Patent foramen ovale or [[ventricular septal defect]] |

#### Mnemonic for Paradoxical Embolism via PFO
Remember the acronym **PFO** for the mechanism of a Paradoxical Embolus:
*   **P**asses directly 
*   **F**rom right heart 
*   **O**ver to the left (bypassing the lungs)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
