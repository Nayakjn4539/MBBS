---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 532
---

# Thebesian Veins
**Synonym:** venae cordis minimae.

#### Anatomical Overview
*   The Thebesian veins are numerous, minute venous channels located directly within the myocardium of the heart.
*   Unlike most veins in the cardiovascular system, these specialized medium-sized veins are completely valveless.
*   They serve as a minor, alternative venous drainage system for the cardiac musculature.

#### Drainage Pathway
*   The Thebesian veins do not drain into the [[coronary sinus]].
*   Instead, they act as independent drainage routes that open directly into the cavities of all four chambers of the heart. 
*   They predominantly empty into the [[right atrium]] through very small foramina located on the endocardial surface of the atrial wall.

#### Eponymous History
*   These venous channels, as well as the valve of the coronary sinus, are named after *Adam Christian Thebesius* (1686–1732), who was a renowned anatomist and pathologist from Leiden, Netherlands.

#### Distinguishing Thebesian Structures
It is a common exam pitfall to confuse the Thebesian *veins* with the Thebesian *valve*. 

| Structure | Anatomical Description | Location / Function |
| :--- | :--- | :--- |
| **Thebesian Veins** | Also recognized as the venae cordis minimae. | Minute, valveless veins draining the myocardium directly into the heart chambers. |
| **Thebesian Valve** | The anatomical valve of the coronary sinus. | Guards the opening of the coronary sinus as it empties into the right atrium. |

#### Venous Drainage of the Heart: Summary
To understand exactly where the Thebesian veins fit within the overall cardiac venous drainage, consider the three major pathways of the heart:
1.  **Coronary Sinus System:** Receives the vast majority of cardiac venous blood via the great, middle, and small cardiac veins, as well as the posterior vein of the left ventricle and the oblique vein of the left atrium.
2.  **Anterior Cardiac Veins:** Drain the anterior surface of the right ventricle and open directly into the right atrium.
3.  **Thebesian Veins (Venae Cordis Minimae):** Open directly into the right atrium and the other three chambers.

> [!warning] Diagram Alert
> illustration showing the interior of the right atrium indicating the tiny foramina where the venae cordis minimae open directly into the chamber

#### Mnemonic
To easily recall the core, high-yield features of the Thebesian Veins, use the mnemonic **TV MAP**:
*   **T** - **T**hebesian veins
*   **V** - **V**alveless
*   **M** - **M**inimae (venae cordis minimae)
*   **A** - **A**ll chambers (open into all four chambers)
*   **P** - **P**ierce directly (empty directly into the chambers, bypassing the coronary sinus)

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
