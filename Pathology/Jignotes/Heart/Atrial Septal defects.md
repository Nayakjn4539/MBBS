---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 394
---

# Atrial Septal defects

### Atrial Septal Defect (ASD)

An Atrial Septal Defect is a structural abnormality within the interatrial partition that allows anomalous blood flow between the atria. It is heavily classified as a type of [[congenital heart disease]] that typically presents initially as an acyanotic condition.

#### Pathophysiology and Haemodynamics
The fundamental haemodynamic alteration in an Atrial Septal Defect is the presence of a left-to-right shunt at the atrial level. Because the pressure in the left side of the heart is typically higher than the right side under normal circumstances, blood flows from the left atrium directly into the right atrium. 
*   This abnormal shunting leads directly to an overall increased pulmonary flow as excess blood is propelled into the pulmonary circulation. 
*   A classic anatomical variant frequently encountered is the fossa ovalis type of defect.

> [!warning] Diagram Alert
> schematic representation of the heart chambers showing a left-to-right shunt across the interatrial septum at the fossa ovalis

#### Morphologic Features
The continuous left-to-right shunting and the resulting increased pulmonary flow exert distinct mechanical and structural stresses on the heart chambers and valves. The morphologic consequences can be broadly divided into changes affecting the right heart (which handles the severe volume overload) and the left heart (which receives a reduced effective volume). 

**Mnemonic to remember the morphological effects of ASD:**
**"RIGHT gets MIGHTY, LEFT is LEFT BEHIND"** 
*(The right side of the heart hypertrophies and enlarges due to volume overload, while the left side undergoes volume atrophy and its valve orifices become smaller).*

Here is a detailed breakdown of the structural effects:

| Cardiac Region | Specific Morphologic Changes |
| :--- | :--- |
| **Right Atrium & Right Ventricle** | Develop volume hypertrophy. <br> Exhibit focal or diffuse endocardial hypertrophy. |
| **Right-Sided Valves** | Enlargement and significant haemodynamic changes are observed in the tricuspid valve and pulmonary valve. |
| **Left Atrium & Left Ventricle** | Undergo volume atrophy due to decreased systemic filling. |
| **Left-Sided Valves** | Demonstrate a small-sized mitral orifice and aortic orifice. |

#### Major Complications: Paradoxical Embolism
While ASDs primarily function as left-to-right shunts, they can act as a direct conduit for a dangerous complication known as a paradoxical embolus. 

*   **Mechanism:** Solid, liquid, or gaseous masses (emboli) that originate in the venous circulation typically travel to the lungs. However, in the presence of an Atrial Septal Defect (or an incompletely closed/[[patent foramen ovale]]), these emboli can bypass the lungs entirely.
*   **Flow Reversal:** By traveling through this defect, the embolus exploits a right-to-left shunt. 
*   **Systemic Consequences:** The venous embolus travels directly into the left side of the heart and is pumped out, where it can block blood flow to the systemic arteries, potentially resulting in distal systemic ischaemia or organ infarction.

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
