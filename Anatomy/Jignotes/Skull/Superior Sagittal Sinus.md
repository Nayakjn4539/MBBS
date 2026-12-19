---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1062
---
# Superior Sagittal Sinus

The superior sagittal sinus is an unpaired dural venous sinus situated within the cranial cavity. It serves as a major venous drainage channel for the brain, meninges, and the cranial vault, ultimately helping to regulate intracranial pressure and reabsorb cerebrospinal fluid (CSF).

#### Anatomical Course and Location
*   **Origin:** It begins anteriorly at the foramen caecum, which is located in the anterior cranial fossa just posterior to the frontal crest.
*   **Path:** The sinus runs anteroposteriorly in the median plane, lodged within the attached (convex) upper margin of the [[falx cerebri]]. 
*   **Surface Projection:** It courses along the nasion-inion midsagittal line on the inner surface of the calvaria. As it travels posteriorly, it becomes progressively wider. It frequently deviates from the exact midline, shifting to the right by up to 11 mm.
*   **Termination:** It ends near the internal occipital protuberance at the confluence of sinuses. From here, the superior sagittal sinus most commonly turns to the right to continue as the right transverse sinus.

> [!warning] Diagram Alert
> Cross-section of the superior sagittal sinus showing its triangular shape within the falx cerebri, lateral venous lacunae, and arachnoid granulations

#### Key Structural Features
*   **Cross-Section:** It is triangular in cross-section, formed by the separation of the endosteal and meningeal layers of the dura mater.
*   **Venous Lacunae:** The sinus features small lateral outpouchings or expansions on either side known as venous lacunae. 
*   **Arachnoid Granulations:** Arachnoid granulations (tufts of arachnoid mater) project directly into the superior sagittal sinus and its lateral venous lacunae. These structures are responsible for the absorption of CSF from the subarachnoid space back into the systemic venous circulation.
*   **Granular Foveolae:** The arachnoid granulations create deep, irregular pits on the inner surface of the skull cap known as granular foveolae, which become larger and more numerous in aged individuals.

#### Tributaries and Communications
The superior sagittal sinus receives venous blood from various structures and maintains critical anastomotic connections with the extracranial venous system.

| Tributary / Communicating Vein | Description |
| :--- | :--- |
| **Superior Cerebral Veins** | Drain the superficial cerebral cortex and empty directly into the sinus. |
| **Parietal Emissary Veins** | Pass through the parietal foramina to connect the superior sagittal sinus with the superficial veins of the scalp. |
| **Nasal Emissary Vein** | Passes through the foramen caecum, connecting the sinus to the veins of the upper part of the nasal cavity. |
| **Superior Anastomotic Vein of Trolard** | Connects the superior sagittal sinus to the superficial middle cerebral vein (of Sylvius). |

*Note: You can easily remember the sinuses that meet at the confluence of sinuses using the mnemonic* **TOSS***:*
*   **T** - **T**ransverse sinus
*   **O** - **O**ccipital sinus
*   **S** - **S**traight sinus
*   **S** - **S**uperior sagittal sinus

#### Clinical Anatomy
*   **Spread of Infection:** [[Emissary veins]] connecting the extracranial veins to the superior sagittal sinus are valveless, allowing blood to flow in either direction to balance intracranial pressure. However, this provides a direct conduit for infections from the scalp or nasal cavity to enter the skull, potentially leading to fatal superior sagittal sinus thrombosis.
*   **Meningiomas:** Meningiomas are benign tumors arising from the cells of the arachnoid villi. Because the arachnoid villi and granulations are heavily concentrated along the superior sagittal sinus and its lateral lacunae, meningiomas are most commonly found originating along the course of this sinus. 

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
