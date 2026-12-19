---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 582
---

# Omentum

### Overview of the Omentum

The term "omentum" (Latin for cover) refers to the large folds of peritoneum that attach the stomach to other abdominal viscera. They provide pathways for the passage of vessels, nerves, and lymphatics, and act as a dynamic defense mechanism within the peritoneal cavity. The two primary divisions are the **Greater Omentum** and the **Lesser Omentum**.

> [!warning] Diagram Alert
> sagittal section of the abdomen showing the reflections of peritoneum and the layers of the greater and lesser omentum

---

### Greater Omentum

The greater omentum is a large, apron-like peritoneal fold derived from the dorsal mesogastrium. It hangs down from the stomach and covers the coils of the small intestine.

#### Attachments and Structure
*   **Origin:** It descends from the lower two-thirds of the greater curvature of the stomach and the proximal part of the duodenum.
*   **Layer Arrangement:** It is composed of **four layers** of peritoneum.
    *   The anterior two layers descend from the stomach to a variable extent and then fold backward and upward upon themselves to form the posterior two layers.
    *   Thus, the first layer becomes the fourth layer, and the second layer becomes the third layer.
    *   **Insertion:** The posterior two layers ascend to attach to the anterior surface of the head and body of the pancreas. Superiorly, the fourth layer is partially fused to the anterior surface of the transverse colon and transverse mesocolon.

#### Contents
*   **Right and left gastroepiploic vessels:** These course between the first and second layers, just inferior to the greater curvature of the stomach.
*   Variable quantities of adipose tissue (fat) and macrophages.

#### Functions
*   **"Abdominal Policeman":** It is highly mobile and wraps around inflamed organs (e.g., an inflamed appendix) to wall off infections and prevent generalized peritonitis.
*   **Healing Power:** The mesothelial cells of the peritoneum can transform into fibroblasts to promote wound healing.
*   **Fat Storage:** It is a major site for storing large amounts of fat, particularly in obese individuals.

---

### Lesser Omentum

The lesser omentum is a double-layered fold of peritoneum derived from the ventral mesogastrium that connects the stomach and duodenum to the liver.

#### Attachments
*   **Inferiorly:** Attached to the lesser curvature of the stomach and the proximal 2.5 cm of the duodenum.
*   **Superiorly:** Attaches to the liver along the lips of the porta hepatis and the fissure for the ligamentum venosum.

#### Subdivisions
It is broadly divided into two ligaments based on its attachments:
1.  **Hepatogastric ligament:** The medial, broader part extending between the stomach and liver.
2.  **Hepatoduodenal ligament:** The lateral, thicker free margin extending between the duodenum and liver.

#### Contents
The contents are regionally distributed based on the attachment sites:
*   **Along the lesser curvature (Hepatogastric part):** Right and left gastric vessels, gastric lymph nodes, and branches of the gastric nerves (vagus and sympathetic).
*   **Within the right free margin (Hepatoduodenal part):** Contains the highly critical Portal triad.
    *   **Proper hepatic artery** (anterior and to the left)
    *   **Bile duct** (anterior and to the right)
    *   **Portal vein** (posterior to both the artery and the duct)
    *   Hepatic plexus of nerves and lymphatics.

**Mnemonic for structures at the Porta Hepatis (Anterior to Posterior):**
**D-A-V**
**D**uct (Bile Duct) 
**A**rtery (Hepatic Artery) 
**V**ein (Portal Vein)

---

### Clinical Anatomy

*   **Pringle Maneuver:** During hepatic surgery or liver trauma, excessive bleeding from the liver can be controlled by placing a vascular clamp across the right free margin of the lesser omentum (hepatoduodenal ligament). This compresses the hepatic artery and portal vein (the portal triad), halting the blood inflow to the liver.
*   **Boundary of the Foramen of Winslow:** The right free margin of the lesser omentum forms the anterior boundary of the Epiploic foramen (Foramen of Winslow), which is the sole communication between the greater sac and the lesser sac (omental bursa).

---

### Summary Comparison Table

| Feature | Greater Omentum | Lesser Omentum |
| :--- | :--- | :--- |
| **Embryological Origin** | Dorsal mesogastrium | Ventral mesogastrium |
| **Gastric Attachment** | Lower 2/3rd of greater curvature | Lesser curvature |
| **Other Attachments** | Transverse colon, Pancreas | Liver (Porta hepatis, fissure for ligamentum venosum) |
| **Number of Layers** | Four | Two |
| **Major Vessels Contained** | Right and left gastroepiploic vessels | Right and left gastric vessels; Portal triad |
| **Primary Clinical Role** | Limits peritoneal infection ("Abdominal policeman") | Pringle maneuver site; limits Epiploic foramen |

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
