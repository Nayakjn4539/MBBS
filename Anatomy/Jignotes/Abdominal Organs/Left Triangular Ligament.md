---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 641
---

# Left Triangular Ligament

**Definition and Embryological Origin**
The left triangular ligament is a distinct double layer of peritoneum that anchors the Left lobe of liver to the undersurface of the respiratory diaphragm. 
*   **Embryological Origin:** It is a direct derivative of the embryonic Ventral mesogastrium (along with the falciform ligament, coronary ligaments, and lesser omentum).

**Anatomical Attachments and Continuity**
The ligament extends for a variable length along the superior border of the left lobe of the liver. It is formed by the reflection of the parietal peritoneum from the diaphragm onto the liver surface, bringing two layers of peritoneum together.
*   **Anterior leaf:** Traced medially, the anterior layer of the left triangular ligament is continuous with the left layer of the [[Falciform ligament]].
*   **Posterior leaf:** Traced medially, the posterior layer is continuous with the left layer of the [[Lesser omentum]].

> [!warning] Diagram Alert
> anterior and superior view of the liver showing the peritoneal reflections including the left triangular ligament, falciform ligament, and lesser omentum

**Topographical Relations**
The left triangular ligament is situated in a highly strategic region of the upper abdomen, acting as a partition between the liver and posterior structures.
*   **Posteriorly:** It lies directly anterior to the abdominal part of the esophagus and the fundus of the stomach. 
*   **Superiorly:** The diaphragm.
*   **Inferiorly:** The superior surface of the left lobe of the liver.

**Clinical and Surgical Anatomy**
*   **Mobilization of the Left Lobe:** Division of the left triangular ligament is a routine and vital surgical step used to mobilize and retract the left lobe of the liver. Once divided, the liver can be folded to the right, providing excellent exposure to the abdominal esophagus, vagal trunks, and the crura of the respiratory diaphragm. This is commonly done during hiatal hernia repairs, esophageal resections, or vagotomies.
*   **Post-Hepatectomy Stabilization and Risk of Torsion:** 
    *   The left triangular ligament is an essential stabilizing factor for the left lobe of the liver. 
    *   During a right hepatectomy (excision of the right lobe of the liver), if the left triangular ligament is also divided, the remaining left lobe becomes highly unstable. 
    *   This destabilization allows the left lobe to rotate or displace into the empty space created under the right half of the diaphragm. 
    *   *Pathological consequence:* This abnormal rotation can kink the hepatic veins (compromising venous outflow) and/or the portal vein branches (compromising portal inflow), leading to severe ischemia and liver dysfunction.
    *   *Surgical Prevention:* If the left triangular ligament is divided, the left lobe must be artificially stabilized, typically by reattaching the falciform ligament to the anterior abdominal wall.

| Feature | Anatomical Description |
| :--- | :--- |
| **Tissue Type** | Double-layered fold of peritoneum |
| **Developmental Source** | Ventral mesogastrium |
| **Connecting Structures** | Left lobe of the liver $\leftrightarrow$ Respiratory diaphragm |
| **Anterior Leaf Continuity** | Left layer of the falciform ligament |
| **Posterior Leaf Continuity** | Left layer of the lesser omentum |
| **Posterior Relations** | Abdominal esophagus, fundus of the stomach |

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
