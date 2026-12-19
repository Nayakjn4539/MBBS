---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 624
---

# Splenic Vein

### Origin and Formation
The splenic vein is a large, straight blood vessel responsible for draining deoxygenated blood from the spleen, portions of the stomach, and the pancreas.
*   **Formation:** It is formed at the hilum of spleen by the union of 5 to 6 trabecular or segmental veins that emerge from the splenic parenchyma. 
*   **Initial Location:** The formation occurs within the splenorenal (lienorenal) ligament.

> [!warning] Diagram Alert
> Course of the splenic vein showing its formation at the spleen, passage behind the pancreas, and union with the superior mesenteric vein to form the portal vein

### Course and Relations
The splenic vein runs a transverse course from left to right across the posterior abdominal wall. Its anatomical relations are highly tested in exams due to its close proximity to several major retroperitoneal structures.

*   **Anterior Relations:** 
    *   Runs posterior to the tail and body of the [[pancreas]]. 
    *   Runs posterior and slightly inferior to the highly tortuous splenic artery.
*   **Posterior Relations:** 
    *   Crosses anterior to the left kidney and the left renal hilum.
    *   Passes anterior to the left sympathetic trunk and the left crus of the respiratory diaphragm.
    *   Crosses anterior to the abdominal aorta. 
    *   *Crucial Note:* It is separated from the abdominal aorta and left sympathetic trunk by the left renal vessels and the superior mesenteric artery.

### Termination
The splenic vein terminates directly posterior to the neck of the pancreas. Here, it unites with the [[superior mesenteric vein]] to form the hepatic portal vein. This junction typically occurs at the level of the transpyloric plane (L1 vertebra).

### Tributaries
The splenic vein receives multiple tributaries along its course, draining the foregut and hindgut derivatives. 

| Tributary Vein | Region Drained | Notes |
| :--- | :--- | :--- |
| **Short gastric veins** | Fundus of the stomach | Reach the splenic vein via the gastrosplenic ligament. |
| **Left gastro-omental (gastroepiploic) vein** | Greater curvature of the stomach | Ascends through the gastrosplenic ligament. |
| **Pancreatic veins** | Body and tail of the pancreas | Multiple small vessels draining directly into the splenic vein. |
| **Posterior gastric vein** | Posterior wall of the stomach | Variable presence; drains into the mid-portion of the splenic vein. |
| **Inferior mesenteric vein** | Hindgut (descending colon, sigmoid colon, upper rectum) | Drains into the splenic vein in approximately 30% of individuals (otherwise joins the superior mesenteric vein or the splenomesenteric angle). |

**Mnemonic for Splenic Vein Tributaries:**
**S L I P S**
*   **S**hort gastric veins
*   **L**eft gastro-omental vein
*   **I**nferior mesenteric vein (often)
*   **P**ancreatic veins
*   **S**plenic segmental veins (roots of formation)

### Clinical Anatomy

*   **Splenic Vein Thrombosis & Portal Hypertension:** 
    *   Obstruction of the splenic vein (often due to pancreatic pathology like chronic pancreatitis or pancreatic cancer) leads to localized portal hypertension. 
    *   This causes reversed venous flow through the short gastric veins, leading to isolated gastric varices (fundal varices) which can rupture and cause life-threatening hematemesis. It also typically presents with splenomegaly.
*   **Splenectomy Considerations:** 
    *   During surgical removal of the spleen, the splenic artery and vein must be carefully isolated and ligated within the splenorenal ligament. 
    *   The splenic vein is typically ligated and divided as the *last* step to allow the maximum autotransfusion of pooled blood from the spleen back into the systemic circulation.
    *   Care must be taken not to injure the tail of the pancreas, which is intimately related to the splenic vessels at the hilum.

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
