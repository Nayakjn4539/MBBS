---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 155
---

# Spread of Cardiac Impulses

### Overview of the Cardiac Conduction System

The continuous and orderly sequence of cardiac contractions relies on a highly specialized cardiac conduction system. This system generates intrinsic [[Action Potential|action potentials]] and ensures they spread rapidly and systematically throughout the myocardium, allowing the atria to contract before the ventricles. 

> [!warning] Diagram Alert
> Sequence of cardiac excitation and the conducting system of the heart showing the SA node, internodal pathways, AV node, Bundle of His, and Purkinje fibers

> **Mnemonic for the Sequence of Cardiac Conduction:**
> **S**end **I**mpulses **A**t **B**ottom **P**eak
> **S**A Node → **I**nternodal pathways → **A**V Node → **B**undle of His → **P**urkinje fibers

### Sequential Spread of Cardiac Impulses

#### 1. Generation at the Sinoatrial (SA) Node
*   **Location:** Junction of the superior vena cava and the right atrium.
*   **Function:** Acts as the normal cardiac pacemaker because it possesses the highest rate of spontaneous rhythmical discharge. 
*   **Action:** Impulses originate here and trigger atrial systole (contraction of the atria).

#### 2. Spread via Atrial Muscle and Internodal Pathways
Once generated, the impulse spreads through the atrial syncytium. The spread is accelerated by specialized conducting bundles known as the internodal pathways:
*   **Anterior internodal tract**
*   **Middle internodal tract** (also known as the tract of Wenckebach)
*   **Posterior internodal tract** (also known as the tract of Thorel)
*   **Bachmann bundle:** A branch of the anterior tract that rapidly conducts the impulse from the right atrium directly to the left atrium, ensuring both atria contract almost simultaneously.

#### 3. Delay at the Atrioventricular (AV) Node
*   **Location:** Right posterior portion of the interatrial septum.
*   **Function:** The AV node delays the transmission of the cardiac impulse from the atria to the ventricles (known as the [[AV nodal delay]]). 
*   **Physiological Significance:** This delay is crucial as it allows the atria sufficient time to empty their blood into the ventricles before ventricular systole begins, optimizing ventricular filling.

#### 4. Conduction through the Bundle of His
*   The Bundle of His (or atrioventricular bundle) is the only normal electrical connection crossing the insulating fibrous tissue ring that separates the atria from the ventricles.
*   **Branching:** Upon crossing the interventricular septum, it immediately divides into the right bundle branch and left bundle branch. The left branch further divides into an anterior fascicle and a posterior fascicle.

#### 5. Distribution by the Purkinje System
*   **Structure:** Purkinje fibers are large, specialized conducting cells with few contractile striations and very low electrical resistance.
*   **Function:** They possess the fastest conduction velocity in the heart. The impulse spreads subendocardially down both sides of the septum, wrapping around the apex, and projecting upward into the ventricular walls.
*   **Physiological Significance:** The exceptionally rapid conduction ensures that all portions of the ventricular myocardium contract almost synchronously, providing a forceful, unified pumping action.

#### 6. Spread to the Ventricular Muscle
*   From the Purkinje fibers, the action potential spreads through the ventricular muscle fibers themselves.
*   The wave of depolarization travels radially from the endocardium outward to the epicardium.

### Role of the Functional Syncytium

The rapid spread of impulses is made structurally possible by the unique cellular architecture of cardiac muscle. 
*   **[[Intercalated discs]]:** Cell membranes that separate individual cardiac myocytes.
*   **[[Gap junctions]]:** Highly permeable communicating junctions located within the intercalated discs. They allow the rapid, low-resistance diffusion of ions (especially calcium ions and sodium ions) between cells.
*   **Dual Syncytia Structure:** The heart consists of an atrial syncytium and a ventricular syncytium, functionally divided by a non-conductive fibrous skeleton. This mandates that impulses *must* pass through the specialized AV node to reach the ventricles.

### Conduction Velocities in Cardiac Tissues

The speed at which the action potential travels varies significantly across different cardiac tissues, perfectly tailored to the functional requirements of each region.

| Cardiac Tissue | Conduction Velocity | Functional Significance |
| :--- | :--- | :--- |
| **Sinoatrial node** | ~0.05 m/s | Slow conduction allows stable pacemaker potential generation. |
| **Internodal pathways** | ~1.0 m/s | Rapidly distributes signals to both atria and the AV node. |
| **Atrioventricular node** | ~0.05 m/s | **Slowest conduction**; creates the essential AV nodal delay. |
| **Bundle of His** | ~1.0 m/s | Quickly shuttles the delayed impulse past the fibrous barrier. |
| **Purkinje fibers** | ~4.0 m/s | **Fastest conduction**; ensures synchronous ventricular contraction. |
| **Ventricular muscle** | ~0.3 - 1.0 m/s | Transmits the impulse from cell-to-cell to execute the pumping force. |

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
