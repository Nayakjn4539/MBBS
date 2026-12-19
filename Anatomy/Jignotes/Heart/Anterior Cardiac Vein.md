---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 531
---

# Anterior Cardiac Vein

### Anterior Cardiac Veins

The **anterior cardiac veins** (or veins of Galen) are a group of small, superficial venous channels situated on the sternocostal (anterior) surface of the heart. Their primary anatomical and physiological role is to drain deoxygenated blood from the anterior wall of the [[Right ventricle]]. 

#### Course and Relations
*   **Origin:** The veins arise from the capillary networks of the anterior myocardium of the right ventricle. 
*   **Ascending Path:** They travel superiorly across the anterior surface of the right ventricle toward the atrioventricular (coronary) sulcus.
*   **Arterial Relation:** As they approach their termination, the anterior cardiac veins cross superficially over the [[Right coronary artery]] located within the right atrioventricular groove.

#### Termination and Venous Drainage
The venous drainage of the heart is predominantly managed by the [[Coronary sinus]], which collects blood from most cardiac veins. However, the anterior cardiac veins represent a major anatomical exception:
*   They **do not** act as tributaries to the coronary sinus. 
*   Instead, they bypass the sinus and open **directly** into the anterior aspect of the [[Right atrium]]. 

> [!warning] Diagram Alert
> anterior view of the heart illustrating the anterior cardiac veins ascending from the right ventricle and crossing the right coronary artery to drain directly into the right atrium

#### Classification of Cardiac Venous Drainage
To understand the anatomical significance of the anterior cardiac veins, it is helpful to categorize the venous drainage of the heart based on their termination points.

| Venous Drainage Route | Associated Veins |
| :--- | :--- |
| **Drain into the Coronary Sinus** | Great cardiac vein, Middle cardiac vein, Small cardiac vein, Posterior vein of the left ventricle, Oblique vein of the left atrium |
| **Drain Directly into the Right Atrium** | **Anterior cardiac veins**, Venae cordis minimae (Thebesian veins) |

#### Mnemonic
To remember the exceptions to coronary sinus drainage (the veins that drain *directly* into the right atrium):
**A**lways **M**ind the **D**irect **A**trium!
*   **A**nterior cardiac veins
*   **M**inimae (Venae cordis minimae)
*   **D**irectly into the **A**trium.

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
