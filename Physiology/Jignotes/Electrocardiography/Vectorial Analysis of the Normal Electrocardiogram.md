---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 256
---

# Vectorial Analysis of the Normal Electrocardiogram

#### The Concept of the Cardiac Vector
A **cardiac vector** is an arrow that represents the instantaneous mean direction of electrical current flow in the heart during the **cardiac cycle**.
*   The **arrowhead** points in the positive direction of the **electrical potential**.
*   The **length** of the arrow is directly proportional to the **voltage** of the generated potential.

#### Vectorial Analysis of Potentials in Different Leads
To determine how much of a given **cardiac vector** is recorded in a specific electrocardiographic lead, the principles of the **Einthoven triangle** are applied.
*   The axes of the three **standard limb leads** (Lead I, Lead II, and Lead III) form an equilateral triangle with the **[[heart]]** located at its functional center.
*   A **projected vector** is drawn by dropping a perpendicular line from the tip of the instantaneous **cardiac vector** to the axis of the chosen lead.
*   If the projected arrow points toward the positive end of the lead's axis, the momentarily recorded **electrocardiogram** wave exhibits a positive (upward) deflection. The instantaneous recorded **voltage** is equal to the length of the projected vector.

> [!warning] Diagram Alert
> Einthoven triangle showing a mean cardiac vector projected onto the axes of Lead I, II, and III

#### Sequential Depolarization of the Ventricles (The QRS Complex)
The **QRS complex** represents the progressive sequence of **depolarization** across the **ventricles**. The sequential generation of vectors dictates the specific deflections recorded on the **electrocardiogram**:
1.  **Initial Septal Depolarization:** The **cardiac impulse** enters the **ventricles** via the **atrioventricular bundle**. The very first region to depolarize is the left endocardial surface of the **interventricular septum** (about 0.01 seconds after the onset of depolarization).
2.  **Bilateral Septal Depolarization:** Depolarization rapidly spreads to involve both endocardial surfaces of the **septum**. 
3.  **Endocardial Surface Depolarization:** The electrical signal continues to spread extensively along the endocardial surfaces of the remainder of both **ventricles**.
4.  **Transmural Spread:** Finally, **depolarization** spreads outward through the **ventricular muscle** mass to the epicardial (outside) surface of the **heart**.

*Because the **left ventricle** has a significantly larger **muscle mass** than the **right ventricle**, the overall instantaneous vector typically points downward and to the left during the majority of the **QRS complex**.*

#### The Mean QRS Vector (Electrical Axis of the Heart)
The **mean QRS vector** represents the average direction of current flow during the entirety of ventricular depolarization.
*   **Normal Axis:** The normal direction of the **mean QRS vector** is generally positioned between **-30° and +110°**.
*   The vector can be approximated by measuring the net difference between the positive and negative peaks of the **QRS complex** from any two **standard limb leads** and plotting them onto the coordinate system of the **Einthoven triangle**.

> [!warning] Diagram Alert
> calculation of the mean QRS vector using the net deflections of Lead I and Lead III on the Einthoven triangle coordinate axes

#### Axis Deviation and High-Voltage QRS
When the **electrical axis** falls outside the normal physiological range, it strongly indicates an underlying anatomical or electrical pathology, such as **ventricular hypertrophy** or a **conduction block**.

| Condition | Axis Range | Common Causes |
| :--- | :--- | :--- |
| **Normal Axis** | -30° to +110° | Healthy **myocardium** and normal **conduction system**. |
| **Left Axis Deviation** | More negative than -30° | **Left ventricular hypertrophy** (e.g., due to **[[systemic hypertension]]**), **left bundle branch block**. |
| **Right Axis Deviation** | More positive than +110° | **Right ventricular hypertrophy** (e.g., due to **[[pulmonary hypertension]]** or **pulmonary valve stenosis**), **right bundle branch block**. |

> **Mnemonic for Axis Deviation using Lead I and aVF:**
> *   **L**eft Axis Deviation: **L**eaves (Lead I is positive/up, aVF is negative/down; their terminal points are "leaving" each other).
> *   **R**ight Axis Deviation: **R**eaches (Lead I is negative/down, aVF is positive/up; their terminal points are "reaching" toward each other).

**High-Voltage QRS Complexes:**
*   A high-voltage **electrocardiogram** (where the sum of the QRS voltages in Leads I, II, and III is > 4 millivolts) usually indicates increased **muscle mass** (**[[hypertrophy]]**).
*   Excessive **[[cardiac muscle]]** generates increased electrical potentials around the **heart**, causing the **mean QRS vector** magnitude to be considerably greater than normal.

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
