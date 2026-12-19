---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 223
---

# Physiological Umbilical Hernia

**Definition:**
The physiological umbilical hernia is a normal, temporary embryological event characterized by the herniation of the rapidly growing midgut loop through the umbilical ring and into the extraembryonic coelom contained within the [[umbilical cord]]. 

> [!warning] Diagram Alert
> Flowchart illustrating the chronological timeline of midgut herniation into the umbilical cord at week 6 and its subsequent reduction at week 10

### Timeline of Events
*   **Onset (Herniation):** The herniation initiates during the **6th week** of intrauterine life.
*   **Reduction (Return):** The intestinal loops return to the expanding abdominal cavity by the **10th week** of development.

### Causes of Herniation
During early embryonic development, the abdominal cavity becomes temporarily too small to accommodate the rapidly developing abdominal viscera. This space restriction forces the midgut into the umbilical cord and is primarily driven by three simultaneous factors:
1.  **Rapid elongation** of the midgut loop (specifically the prearterial segment).
2.  **Massive growth** of the developing [[liver]].
3.  **Expansion** of the developing mesonephros (primitive kidney).

*Mnemonic for causes:* **L I M P** 
**L**iver growth, **I**ntestine elongation, **M**esonephric **P**roliferation restricts the abdominal space!

### Events Occurring During Herniation
While inside the umbilical cord, the midgut loop undergoes a crucial morphological change:
*   **Primary Rotation:** The midgut loop rotates **90 degrees counterclockwise** around the axis formed by the [[superior mesenteric artery]].
*   *(Note: The remaining 180 degrees of the total 270-degree rotation occurs later, as the gut returns to the abdominal cavity during the reduction phase)*.

### Clinical Correlates & Congenital Anomalies
Failure of the normal herniation and reduction process leads to several severe anterior abdominal wall defects:

*   **Omphalocele (Exomphalos):**
    *   Occurs due to the failure of the physiological umbilical hernia to reduce. The coils of intestine (and sometimes other organs like the liver) fail to return to the abdominal cavity.
    *   The herniated contents protrude directly through the umbilical ring.
    *   **Key feature:** The herniated contents are enclosed and protected by a translucent sac made of [[amnion]].
    *   It carries a high risk of associated chromosomal abnormalities and multiple congenital anomalies, such as the OEIS complex (Omphalocele, Exstrophy of cloaca, Imperforate anus, Skeletal anomalies).

*   **Gastroschisis:**
    *   A paraumbilical defect in the anterior abdominal wall, typically occurring to the right of the [[umbilicus]].
    *   **Key feature:** The eviscerated intestines protrude directly into the amniotic cavity and are **NOT covered by a sac** or amnion, leaving the bowel freely exposed to [[amniotic fluid]].
    *   Unlike omphalocele, it is typically an isolated defect without high associations with genetic anomalies.

*   **Congenital Umbilical Hernia:**
    *   Occurs when there is a focal defect in the muscle layer and skin at the umbilicus.
    *   The protruding contents are covered by [[peritoneum]] and subcutaneous tissue rather than just bare amnion.

**Table: Comparison of Major Anterior Abdominal Wall Defects**

| Feature | Omphalocele | Gastroschisis |
| :--- | :--- | :--- |
| **Pathogenesis** | Failure of physiological hernia reduction | Defect in the anterior abdominal wall |
| **Location** | Central (directly through the umbilical ring) | Paraumbilical (usually right-sided) |
| **Sac Covering** | **Present** (covered by amnion) | **Absent** (bare bowel exposed) |
| **Umbilical Cord Insertion** | Inserts directly into the apex of the sac | Inserts normally, adjacent to the defect |
| **Associated Anomalies** | High incidence (e.g., chromosomal, OEIS complex) | Low incidence (usually an isolated defect) |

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
