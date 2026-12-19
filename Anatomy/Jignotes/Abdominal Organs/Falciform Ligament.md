---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 638
---

# Falciform Ligament

The falciform ligament is a thin, sickle-shaped, anteroposterior double fold of [[Peritoneum]] that connects the liver to the anterior abdominal wall and the diaphragm. 

#### Attachments and Extent
*   **Anteriorly:** It attaches to the posterior aspect of the anterior abdominal wall, extending inferiorly down to the level of the [[Umbilicus]].
*   **Superiorly:** It attaches to the undersurface of the respiratory diaphragm. In this superior region, it narrows to a depth of 1–2 cm as the distance between the liver and anterior abdominal wall decreases.
*   **Posteriorly:** It connects to the anterosuperior surface of the [[Liver]].

#### Peritoneal Reflections
The falciform ligament consists of two layers of peritoneum that diverge and reflect at specific anatomical landmarks:
1.  **Superior Divergence:** Upon reaching the liver, the two peritoneal layers separate to enclose it, adhering firmly to its surface. These layers reflect laterally to form the **superior layer of the coronary ligament** on the right side and the **left triangular ligament** on the left side.
2.  **Inferior Free Margin:** The inferior aspect of the falciform ligament forms a free border where the two peritoneal layers become continuous with each other to enclose its contents.

> [!warning] Diagram Alert
> sagittal and superior views showing the reflections of the falciform ligament between the liver and anterior abdominal wall

#### Contents and Embryological Origin
The falciform ligament serves as a conduit for embryological remnants and vascular structures. 

| Feature | Anatomical Description |
| :--- | :--- |
| **Embryological Origin** | Derived entirely from the **ventral mesogastrium**. |
| **Primary Contents** | 1. **[[Ligamentum teres hepatis]]** (round ligament of the liver), which is the fibrous remnant of the embryonic left umbilical vein. <br> 2. **Paraumbilical veins**, which connect the portal vein system to the systemic veins of the anterior abdominal wall. |

*Mnemonic to remember the contents:* **F**riendly **L**ivers **P**urify
*   **F**alciform Ligament contains:
*   **L**igamentum teres hepatis
*   **P**araumbilical veins

#### Clinical Anatomy
*   **Cullen's Sign (Periumbilical Ecchymosis):** The peritoneal continuity of the falciform ligament provides a tracking pathway for pathological fluids. Blood from a retroperitoneal hemorrhage (such as in cases of *acute hemorrhagic pancreatitis*) can track beneath the peritoneum. It travels via the lesser omentum and the falciform ligament to reach the subcutaneous tissue of the anterior abdominal wall, appearing as a characteristic hemorrhagic blue-purple discoloration around the umbilicus.
*   **Portosystemic Anastomoses:** In cases of portal hypertension (e.g., from liver cirrhosis), the paraumbilical veins within the falciform ligament engorge and dilate as blood is forced away from the liver toward the systemic circulation. This can manifest visibly on the abdomen as *Caput Medusae*.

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
