---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 153
---

# Conducting System of the Heart

The human heart possesses a specialized rhythmic and conductive system responsible for generating electrical impulses and conducting them rapidly throughout the myocardium. This continuous succession of contractions is known as cardiac rhythmicity.

> [!warning] Diagram Alert
> Anatomy of the conducting system of the heart showing SA node, internodal pathways, AV node, Bundle of His, bundle branches, and Purkinje fibers

#### 1. Sinoatrial Node (SA Node)
The sinoatrial node acts as the primary **pacemaker** of the heart because it possesses the highest rate of spontaneous rhythmical discharge. 
*   **Location:** Located in the superior posterolateral wall of the right atrium, immediately below and slightly lateral to the opening of the superior vena cava.
*   **Structure:** It is a small, flattened, ellipsoid strip of specialized cardiac muscle measuring about 3 mm wide, 15 mm long, and 1 mm thick. The fibers contain almost no contractile muscle filaments.
*   **Function:** Generates the normal rhythmical impulse. The [[action potential]] generated here spreads immediately into the adjacent atrial muscle wall via [[gap junctions]]. 
*   **Intrinsic Rate:** 60 to 100 impulses per minute.

#### 2. Internodal Pathways
These are specialized bands of atrial fibers that conduct the electrical impulse from the sinoatrial node to the atrioventricular node faster than ordinary atrial muscle. 
*   **Anterior Internodal Tract:** Sweeps anteriorly around the superior vena cava. 
    *   *Note:* It gives off a branch known as **Bachmann's bundle** (anterior interatrial band) which conducts the impulse from the right atrium to the left atrium.
*   **Middle Internodal Tract:** Also known as the **tract of Wenckebach**.
*   **Posterior Internodal Tract:** Also known as the **tract of Thorel**.

#### 3. Atrioventricular Node (AV Node)
The atrioventricular node is the only normal electrical connection between the atria and the ventricles, as they are otherwise separated by a non-conducting fibrous skeleton.
*   **Location:** Situated in the right posterior portion of the interatrial septum.
*   **Function:** Delays the transmission of the cardiac impulse from the atria to the ventricles.
*   **AV Nodal Delay:** The conduction velocity in the AV node is the slowest in the entire heart (0.05 m/s). This physiological delay (totaling about 0.16 seconds before the impulse reaches the ventricular muscle) ensures that atrial systole is completed and the ventricles are fully filled with blood before ventricular contraction begins.

#### 4. Bundle of His (AV Bundle)
The Bundle of His continues from the AV node and penetrates the fibrous tissue ring separating the atria and ventricles.
*   **Function:** It is specialized for one-way conduction from the atria into the ventricles, preventing re-entry of cardiac impulses backward from the ventricles to the atria.

#### 5. Bundle Branches
The Bundle of His runs subendocardially down the right side of the interventricular septum for a short distance before dividing.
*   **Right Bundle Branch:** Conducts impulses to the right ventricle.
*   **Left Bundle Branch:** Conducts impulses to the left ventricle. It further divides into two major fascicles:
    *   *Left Anterior Fascicle* 
    *   *Left Posterior Fascicle*

#### 6. Purkinje System
The Purkinje fibers are large, specialized conducting cells that spread from the apex of the heart upward to all parts of the ventricular myocardium.
*   **Structure:** They are much larger than normal ventricular muscle fibers and contain very few contractile fibrils.
*   **Function:** They have the highest conduction velocity in the heart (4 m/s). This rapid conduction allows the impulse to be transmitted almost simultaneously to the entire ventricular muscle mass, leading to a synchronous, highly effective, and coordinated pumping contraction.

---

### Conduction Velocities in Cardiac Tissues
The speed of the electrical impulse varies significantly across the different tissues of the conducting system to optimize cardiac hemodynamics.

| Tissue | Conduction Velocity (m/s) |
| :--- | :--- |
| Sinoatrial node | 0.05 |
| Internodal pathways | 1.0 |
| Atrioventricular node | 0.05 |
| Bundle of His | 1.0 |
| Purkinje fibers | 4.0 |
| Ventricular muscle | 1.0 (0.3 - 0.5 in some estimates) |

---

### Hierarchy of Cardiac Pacemakers
If the primary pacemaker fails, lower structures can assume the pacemaking role, though at progressively slower inherent rates. 

| Pacemaker Tissue | Inherent Discharge Rate (beats/min) |
| :--- | :--- |
| Sinoatrial node | 60 - 100 |
| Atrioventricular node | 40 - 60 |
| Purkinje fibers | 15 - 40 |

> **Mnemonic to remember the pathway of conduction:**
> "**S**ome **A**thletes **B**ecome **P**rofessionals"
> **S** = **S**A Node
> **A** = **A**V Node
> **B** = **B**undle of His (and Branches)
> **P** = **P**urkinje Fibers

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
