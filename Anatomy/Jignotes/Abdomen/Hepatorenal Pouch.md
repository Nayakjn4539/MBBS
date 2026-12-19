---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 591
---

# Hepatorenal Pouch

# Hepatorenal Pouch (Morrison's Pouch)

The **Morrison's pouch** (also known as the hepatorenal pouch, right subhepatic space, or right posterior subphrenic space) is a highly significant intraperitoneal space located within the abdominal cavity. It lies primarily between the inferior surface of the right lobe of the liver and the superior pole of the right kidney. 

### Anatomical Boundaries
The boundaries of the hepatorenal pouch are formed by several key abdominal viscera and peritoneal reflections. 

| Aspect | Anatomical Structures |
| :--- | :--- |
| **Anterior** | 1. Inferior (posteroinferior) surface of the right lobe of the liver <br> 2. Gallbladder |
| **Posterior** | 1. Right suprarenal gland <br> 2. Upper part of the right kidney <br> 3. Second (descending) part of the duodenum <br> 4. Right colic flexure (hepatic flexure) <br> 5. Transverse mesocolon <br> 6. Part of the head of the pancreas |
| **Superior** | Inferior layer of the coronary ligament |
| **Inferior** | Opens freely into the general peritoneal cavity |
| **Lateral** | Right lateral abdominal wall |

**Mnemonic for Posterior Boundaries of Morrison's Pouch:**
***"S**ome **K**ids **D**o **H**ate **P**laying **T**ennis"*
*   **S** – **S**uprarenal gland (right)
*   **K** – **K**idney (upper part of the right kidney)
*   **D** – **D**uodenum (2nd/descending part)
*   **H** – **H**epatic flexure (right colic flexure)
*   **P** – **P**ancreas (part of the head)
*   **T** – **T**ransverse mesocolon

### Communications
The hepatorenal pouch is not an isolated compartment; it freely communicates with other areas of the peritoneal cavity, which facilitates the movement of normal peritoneal fluid or pathological exudates:
*   **Left / Medial Communication:** Communicates directly with the **omental bursa** (lesser sac) via the **epiploic foramen** (Foramen of Winslow).
*   **Inferior Communication:** Continuous inferiorly with the **right paracolic gutter**, which runs along the lateral aspect of the ascending colon down to the right iliac fossa and pelvis.

> [!warning] Diagram Alert
> sagittal and transverse views showing the boundaries of the hepatorenal pouch and its communications with the omental bursa and right paracolic gutter

### Clinical Anatomy & Applied Significance

**1. Most Dependent Area in the Supine Position**
*   When a patient is lying flat on their back (supine position), the hepatorenal pouch is the deepest (most dependent) part of the abdominal cavity proper.
*   *Clinical Consequence:* Any free fluid in the peritoneal cavity—such as ascites, blood from a ruptured organ (e.g., liver or spleen trauma), or pus—tends to gravitate and collect in this pouch. 

**2. Subphrenic Abscess Formation**
*   The hepatorenal pouch is the most common site for a **subphrenic abscess**.
*   *Pathogenesis:* Infection can easily spread into this space from surrounding structures. Common sources of infection include:
    *   A perforated gallbladder (cholecystitis).
    *   A ruptured appendix (appendicitis), where purulent fluid tracks *upward* from the right iliac fossa along the right paracolic gutter into Morrison's pouch.
    *   Perforated duodenal or gastric ulcers.

**3. Diagnostic Imaging**
*   Because fluid accumulates here early in pathological states, ultrasound (like the FAST scan in trauma) routinely evaluates the hepatorenal recess for the presence of free fluid (appearing as a dark, anechoic strip between the bright liver and the kidney).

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
