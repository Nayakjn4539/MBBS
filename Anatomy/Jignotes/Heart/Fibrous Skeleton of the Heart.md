---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 523
---

# Fibrous Skeleton of the Heart

The fibrous skeleton of the heart is a complex, dense connective tissue framework that serves as the central structural foundation for the heart. It consists primarily of fibrous rings (anuli fibrosi) that surround the atrioventricular (AV) and arterial orifices, along with adjoining connecting masses of fibrous tissue. 

#### Core Components
The fibrous skeleton is composed of distinct rings and connecting trigones that bind the cardiac orifices together:

| Component | Description |
| :--- | :--- |
| **Atrioventricular (AV) Rings** | Dense collagenous rings surrounding the mitral and tricuspid valves. They are classically shaped in the form of a "figure of 8". |
| **Arterial Rings** | Fibrous rings surrounding the aortic and pulmonary valve orifices. |
| **Right Fibrous Trigone** | A dense triangular mass of connective tissue connecting the aortic ring and the right AV (tricuspid) ring. It is intimately associated with the *central fibrous body*. |
| **Left Fibrous Trigone** | A smaller fibrous mass connecting the aortic ring to the left AV (mitral) ring. |
| **Associated Tendons** | Includes the **Tendon of Todaro** (extending from the central fibrous body) and the **Tendon of the infundibulum** (connecting the pulmonary trunk to the aortic root). |

#### Key Functions of the Fibrous Skeleton

1. **Structural Attachment:** It provides a rigid base of attachment for the [[cardiac muscle]] fibers of both the atria and the ventricles. The ventricular muscle fibers form long loops that anchor into this skeleton, allowing blood to be efficiently "wrung out" of the chambers during systole.
2. **Valve Competency:** The dense fibrous tissue rings encircle the valve orifices, providing a stable foundation that prevents the orifices from dilating under the immense pressure of ventricular contraction, thereby keeping the cardiac valves competent.
3. **Electrical Insulation:** It acts as a critical electrical insulator between the atria and the ventricles. There is absolutely *no muscular continuity* across these fibrous rings, which ensures that electrical impulses cannot spread randomly from the atria to the ventricles.
4. **Conduction Pathway:** While it isolates the chambers electrically, it provides a specific, controlled passageway for the atrioventricular bundle (Bundle of His), which is the sole normal conductive bridge connecting the atria and ventricles.
5. **Septal Attachment:** It provides the structural attachment point for the membranous part of the interventricular septum.

> [!warning] Diagram Alert
> superior view of the fibrous skeleton of the heart showing the atrioventricular and arterial rings with the atria removed

#### Mnemonic for Functions
To remember the primary functions of the fibrous skeleton, use the mnemonic **SIVA**:
* **S**upport (Framework for the membranous septum and overall anatomy)
* **I**nsulator (Electrically isolates atria from ventricles)
* **V**alve competency (Prevents dilation of orifices during systole)
* **A**ttachment (Anchors cardiac muscle fibers)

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
