---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 440
---

# Manubriosternal Joint

The manubriosternal joint is a highly significant anatomical articulation in the thoracic cage, serving both as a functional joint during respiration and as a critical topographical landmark for clinical examination. 

#### Joint Characteristics
*   **Type of Joint:** It is primarily a secondary cartilaginous joint (also known as a symphysis). 
*   **Articular Surfaces:** The joint is formed by the articulation between the inferior border of the manubrium and the superior border of the body of the sternum. 
*   **Structural Composition:** The bony surfaces are covered by [[hyaline cartilage]] and are connected by an intervening [[fibrocartilage]] disc. 
*   **Anatomical Variations:** In some cases, the central part of the fibrocartilage disc may be absorbed, making the joint appear as a synovial joint. With advancing age (typically in individuals over 30 years), the joint may ossify and become fused, a condition known as synostosis.

#### Topography: The Sternal Angle of Louis
The articulation between the manubrium and the body of the sternum forms a slight transverse ridge that is convex forwards. This palpable prominence is called the sternal angle or the angle of Louis.
*   **Location:** It is palpable roughly 5 to 7 cm inferior to the jugular notch (or suprasternal notch).
*   **Anterior Alignment:** It corresponds laterally to the articulation of the second costal cartilage with the [[sternum]].
*   **Posterior Alignment:** A horizontal plane extending backwards from the sternal angle (the sternal plane) intersects the vertebral column at the level of the [[intervertebral disc]] between the T4 vertebra and T5 vertebra.

> [!warning] Diagram Alert
> sagittal cross-section of the thorax showing the horizontal plane at the level of the manubriosternal joint intersecting the T4-T5 intervertebral disc and the major structures passing through this plane

#### Functional Anatomy and Movements
*   The manubriosternal joint permits a small range of angulation between the longitudinal axes of the manubrium and the sternal body. 
*   These slight anteroposterior displacements are essential for the movement of the ribs during the respiratory cycle, specifically contributing to the **pump-handle movement** that increases the anteroposterior diameter of the thoracic cavity.

#### Key Anatomical Events at the Sternal Angle
The transverse plane passing through the manubriosternal joint represents one of the most important reference planes in human anatomy. It acts as the boundary between the [[superior mediastinum]] and the [[inferior mediastinum]]. 

The following major anatomical events occur exactly at this level:

| Organ System | Major Anatomical Event at the Sternal Angle |
| :--- | :--- |
| **Respiratory** | The [[trachea]] bifurcates into the right and left principal bronchi. |
| **Arterial** | The [[ascending aorta]] ends, the [[arch of aorta]] begins, arches over, and ends here to continue as the descending thoracic aorta. |
| **Arterial** | The [[pulmonary trunk]] divides into the right and left [[pulmonary arteries]]. |
| **Venous** | The [[azygos vein]] arches anteriorly over the root of the [[right lung]] to drain into the [[superior vena cava]]. |
| **Lymphatic** | The [[thoracic duct]] crosses from the right side of the vertebral column to the left side at T5, reaching the left side at this exact level. |
| **Nervous** | The superficial and deep cardiac plexuses are situated at this level. |
| **Cardiac** | Marks the upper anatomical limit of the base of the heart. |

> **Mnemonic for the Sternal Angle Events:**
> Remember **"RAT BATPAC"** to recall the major structures dividing, beginning, or ending at this crucial plane:
> **R**ib 2 articulation
> **A**ortic arch (begins and ends)
> **T**racheal bifurcation
> **B**ronchi (formation of principal bronchi)
> **A**zygos vein arches over into SVC
> **T**horacic duct crosses to the left
> **P**ulmonary trunk bifurcation
> **A**ngle of Louis
> **C**ardiac plexus / Cardiac base limit

#### Clinical Anatomy
*   **Rib Counting:** Because the [[first rib]] is mostly obscured by the [[clavicle]], the sternal angle serves as the most reliable clinical landmark for identifying the [[second rib]]. Physicians count the ribs and intercostal spaces downwards starting from the second costal cartilage at this joint.
*   **Trauma and Dislocation:** True dislocation of the manubriosternal joint is exceedingly rare due to the powerful ligamentous attachments bridging the bones. During high-energy blunt trauma to the chest, it is far more common for a fracture to occur through the manubrium itself rather than a disruption of the joint.
*   **Lethal Penetrating Injuries:** The sternal angle lies immediately anterior to critical structures, notably the arch of aorta and the [[carina]] of the trachea. Any penetrating injury or severe crush injury at the level of the manubriosternal joint has a high probability of being instantly lethal due to massive hemorrhage or airway transection.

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
