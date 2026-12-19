---
status: pending
tags: []
subject: Anatomy
topic: Head And Face
up: 1076
---
# Diploic Veins

### Definition and Core Characteristics
**Diploic veins** are large, thin-walled, and valveless venous channels located within the **diploë** (the spongy, cancellous bone separating the inner and outer compact tables of the cranial vault). 
*   **Function:** They drain deoxygenated blood and newly formed blood cells (erythrocytes, leukocytes, and platelets) from the **red bone marrow** of the cranial bones into the superficial veins of the scalp and the intracranial **dural venous sinuses**.
*   **Development:** They are not fully formed at birth but develop and become prominent as the diploë forms (typically around 4 years of age when the two tables of the skull differentiate). 
*   *Exceptions:* Certain bones of the skull, such as the vomer and the pterygoid plates of the sphenoid, lack diploë and therefore do not contain diploic veins.

> [!warning] Diagram Alert
> cross-section of the cranial vault showing the inner and outer compact tables, spongy diploic space, diploic veins, and their anastomotic connections to dural venous sinuses and extracranial scalp veins

---

### Classification and Drainage of Major Diploic Veins
There are four main trunks of diploic veins on each side of the skull. They communicate freely with one another within the bone marrow spaces.

| Name of Diploic Vein | Anatomical Location & Course | Drainage Pathway (Intracranial / Extracranial) |
| :--- | :--- | :--- |
| **Frontal Diploic Vein** | Confined to the frontal bone; emerges through the supraorbital foramen. | Drains outwards into the **supraorbital vein** and inwards into the **superior sagittal sinus**. |
| **Anterior Temporal (Parietal) Diploic Vein** | Confined to the frontal and parietal bones; courses through the greater wing of the sphenoid bone. | Drains outwards into the **anterior deep temporal vein** and inwards into the **sphenoparietal sinus**. |
| **Posterior Temporal (Parietal) Diploic Vein** | Situated in the parietal bone; passes through an opening at the mastoid angle of the parietal bone or the mastoid foramen. | Drains internally into the **transverse sinus**. |
| **Occipital Diploic Vein** *(Largest)* | Confined entirely to the occipital bone; emerges through a foramen in the occipital bone. | Drains outwards into the **occipital vein** and inwards into the **transverse sinus** or the **confluence of sinuses**. |
| **Small Unnamed Diploic Veins** | Surround the superior sagittal sinus. | Pierce the inner table of the skull to drain directly into the **venous lacunae** adjacent to the superior sagittal sinus. |

**💡 Mnemonic to remember the four main Diploic Veins:**
**F**our **A**natomists **P**ass **O**ut 
*   **F**rontal
*   **A**nterior temporal
*   **P**osterior temporal
*   **O**ccipital

---

### Applied and Clinical Anatomy
*   **Pathway for Infection:** Because diploic veins are valveless and communicate freely with both the extracranial veins of the scalp (via emissary veins) and the intracranial venous sinuses, they can act as a direct conduit for the spread of superficial scalp infections to the brain and meninges, potentially leading to fatal conditions like *dural venous sinus thrombosis* or *meningitis*.
*   **Diploic vs. Emissary Veins:** While often confused, *diploic veins* are specifically confined within the cancellous bone (diploë) to drain the marrow, whereas *emissary veins* directly pierce through both the inner and outer tables of the skull to connect the extracranial venous system with the intracranial venous sinuses.
*   **Radiological Significance:** On skull radiographs, the irregular, worm-like, and branching radiolucent channels produced by diploic veins (especially the prominent parietal and occipital branches) are normal variants. However, they become markedly enlarged and more prominent in cases of raised intracranial pressure or in certain skull pathologies.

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
