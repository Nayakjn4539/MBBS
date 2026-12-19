---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 144
---
# Transverse Tubules

### Transverse Tubules (T-Tubules) in Cardiac Muscle

#### Overview
**Transverse tubules** (commonly referred to as **T-tubules**) are deep, tube-like invaginations of the **[[sarcolemma]]** (cell membrane) that penetrate into the interior of the **cardiac muscle fiber**. 
*   **Primary Function**: They facilitate the rapid transmission of the **cardiac action potential** from the surface of the cell to its deepest interior regions. This allows for the simultaneous excitation and synchronous contraction of all **myofibrils** within the cell. 

#### Structural Characteristics
*   **Anatomic Location**: In cardiac muscle, T-tubules are specifically positioned at the **Z lines** of the **sarcomere**. This anatomic arrangement results in exactly **one T-tubule per sarcomere**.
*   **The Diad Structure**: A single T-tubule in a cardiac muscle cell physically aligns with only one **terminal cistern** of the adjacent **[[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]]** (SR). This paired structural complex is known as a **diad**. 
*   **Development and Connection**: The physical connections between the T-tubules and the sarcoplasmic reticulum in the heart are fewer and generally *not as well developed* as the dense connections found in skeletal muscle.

> [!warning] Diagram Alert
> Schematic diagram comparing the Diad structure at the Z line in cardiac muscle versus the Triad structure at the A-I junction in skeletal muscle

#### Role in [[Excitation-Contraction Coupling]]
The T-tubules are the critical command centers for **excitation-contraction coupling**—the mechanism converting electrical signals into mechanical pumping of the heart:
1.  **Impulse Conduction**: As the [[action potential]] spreads across the sarcolemma, it dives directly into the cell interior along the membranes of the T-tubules.
2.  **Calcium Influx**: During the **plateau phase** (phase 2) of the cardiac action potential, the depolarized T-tubule membrane causes a permeability change. Voltage-gated **L-type calcium channels** (also known as **dihydropyridine receptors**) located densely within the T-tubule open.
3.  **Triggering Contraction**: **[[Calcium|Calcium ions]]** flow down their electrochemical gradient from the [[extracellular fluid]] inside the T-tubule into the sarcoplasm. This small but essential influx of calcium binds to **ryanodine receptors** on the adjacent sarcoplasmic reticulum, triggering a massive secondary release of stored calcium into the myoplasm to catalyze muscle contraction.

#### Comparison: Cardiac vs. Skeletal Muscle T-Tubules
To fully understand the unique nature of cardiac T-tubules, they are frequently contrasted with those found in the somatic motor system:

| Feature | Cardiac Muscle | [[Physiological Anatomy of Skeletal Muscle\|Skeletal Muscle]] |
| :--- | :--- | :--- |
| **Anatomic Location** | At the **Z lines** | At the **A-I band junctions** |
| **Quantity** | One per **sarcomere** | Two per **sarcomere** |
| **SR Association** | Forms a **diad** (1 T-tubule + 1 SR cistern) | Forms a **triad** (1 T-tubule + 2 SR cisternae) |
| **Calcium Dependency** | Highly dependent on $Ca^{2+}$ influx from the extracellular fluid via T-tubules | Rely primarily on internal SR calcium release triggered mechanically |
| **SR Connections** | Less developed and fewer in number | Highly developed and dense |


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
