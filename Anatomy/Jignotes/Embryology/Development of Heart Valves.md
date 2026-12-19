---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 246
---

# Development of Heart Valves

### Development of Atrioventricular (AV) Valves

The [[atrioventricular valves]] (the mitral valve and tricuspid valve) develop to regulate blood flow between the atria and ventricles. 

*   **Origin:** They are formed by the localized proliferation of connective tissue under the endocardium of the right and left atrioventricular canals. 
*   **Cushion Formation:** The development begins with internal endocardial projections that cover a myocardial basement membrane, extracellular matrix, and mesenchymal cells. 
*   **Excavation Process:** 
    *   As the ventricular myocardium thickens and expands, the subendocardial proliferations (valve swellings) are excavated and hollowed out from the ventricular side by the force of the bloodstream.
    *   This hollowing-out process frees the valvular leaflets from the thick myocardial wall, leaving them attached to the ventricular wall only by thin muscular strands.
*   **Formation of Supporting Structures:** 
    *   The muscular tissue in these thin strands eventually degenerates and is replaced by dense fibrous connective tissue, forming the chordae tendineae.
    *   These cords remain attached to thickened muscular projections of the ventricular wall known as the papillary muscles.

> [!warning] Diagram Alert
> Flowchart illustrating the excavation of the ventricular wall leading to the formation of valve leaflets, chordae tendineae, and papillary muscles

### Development of Semilunar Valves

The [[semilunar valves]] (the aortic valve and pulmonary valve) develop at the arterial pole to regulate outflow from the ventricles to the great vessels.

*   **Origin:** They are derived from the endocardial cushions located within the myocardial outflow tract, specifically at the junction of the truncus arteriosus and the conus cordis.
*   **Role of Neural Crest Cells:** These outflow cushions become actively populated by migrating [[neural crest cells]] and pharyngeal mesenchyme, which aid in their fusion across the tract.
*   **Septation and Leaflet Formation:**
    *   Two main cushions (right and left) appear in the wall of the conus and truncus. They grow and fuse to form the aorticopulmonary septum.
    *   The myocardial wall surrounding these fused cushions splits, giving rise to the distinct aortic root and pulmonary root.
    *   What remains of the fused main cushions will develop into the right and left adjacent pulmonary and coronary leaflets.
    *   Simultaneously, two smaller intercalated cushions appear on opposite sides of the fused main cushions. These give rise to the non-adjacent leaflets of the aortic valve and pulmonary valve.
*   **Excavation:** Similar to the AV valves, the distal parts of these cushions become excavated from the arterial wall to form the cup-shaped valvular leaflets and their corresponding valvular sinuses.
*   **Rotation and Definitive Position:** The developing vessels undergo an anticlockwise rotation. It is only after this rotation that the cusps acquire their definitive anatomical relationships:
    *   **[[Pulmonary trunk]]:** 1 posterior cusp, 2 anterior cusps.
    *   **[[Aorta]]:** 1 anterior cusp, 2 posterior cusps.

### Formation of the Fibrous Skeleton

*   The anulus fibrosus (the collagenous ring supporting the valves) develops at the sites of myocardial disruption between the atria and ventricles.
*   This structure physically separates the atrial and ventricular myocardial masses, providing electrical insulation and acting as a sturdy attachment point for the cardiac valves.
*   While it completely surrounds the atrioventricular valves and partially surrounds the aortic valve, the pulmonary valve is not fully connected to it.

### Comparison of Heart Valves Development

| Feature | Atrioventricular Valves (Mitral & Tricuspid) | Semilunar Valves (Aortic & Pulmonary) |
| :--- | :--- | :--- |
| **Origin** | Endocardial cushions of the atrioventricular canal | Endocardial cushions of the truncus arteriosus and conus |
| **Key Cell Populations** | Endocardium-derived mesenchymal cells | Endocardium-derived mesenchyme + neural crest cells |
| **Supporting Apparatus** | Chordae tendineae and papillary muscles | None (cup-shaped leaflets attached directly to arterial root) |
| **Anulus Fibrosus Connection**| Fully surrounded by the fibrous ring | Aorta partially surrounded; Pulmonary trunk is disconnected |

### Clinical Anatomy & Congenital Anomalies

*   **Bicuspid Aortic Valve:** The most common congenital cardiac anomaly. It often results from the aberrant fusion of two leaflets into one large leaflet, predisposing the patient to aortic dilation and dissection later in life.
*   **[[Tricuspid Atresia]]:** Occurs when the right atrioventricular junction fails to expand normally during septation. The tricuspid valve remains atretic (closed/absent), usually co-existing with an atrial septal defect and a hypoplastic [[right ventricle]].
*   **Ebstein's Anomaly:** A malformation where the septal and inferior leaflets of the tricuspid valve are displaced and attached abnormally deep into the right ventricular chamber. This causes right ventricular volume overload and severe valve regurgitation.
*   **Valvular Stenosis/Valvular Atresia:** Narrowing or complete occlusion of the valve orifices. For example, [[pulmonary stenosis]] is a classic component of Fallot's tetralogy.

### Mnemonics

*   **Valve Location:** **LAB RAT** 
    *   **L**eft **A**trium = **B**icuspid valve (Mitral)
    *   **R**ight **A**trium = **T**ricuspid valve
*   **Semilunar Cusp Orientation (Fetal):** **P-P A-A**
    *   **P**ulmonary valve = 1 **P**osterior cusp
    *   **A**ortic valve = 1 **A**nterior cusp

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
