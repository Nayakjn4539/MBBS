---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 584
---

# Lesser Omentum

The Lesser Omentum is a double-layered fold of peritoneum that suspends the lesser curvature of the stomach and the proximal part of the duodenum from the liver. Embryologically, it represents a derivative of the ventral mesogastrium.

> [!warning] Diagram Alert
> sagittal section showing reflections of the lesser omentum from the liver to the stomach and its relation to the lesser sac

### Attachments
The attachments of the lesser omentum define its position and relationship with the surrounding foregut structures:
1. **Superior Attachment (Liver):** The line of attachment forms an inverted ‘L’ shape on the visceral surface of the liver.
   * *Vertical limb:* Attached to the depth of the fissure for the ligamentum venosum.
   * *Horizontal limb:* Attached to the margins of the porta hepatis.
2. **Inferior Attachment:** It attaches along the lesser curvature of the stomach and extends to the upper border of the proximal 2 cm (first part) of the duodenum.

### Subdivisions
Based on its attachments, the lesser omentum is anatomically divided into two contiguous ligaments:
*   **Hepatogastric ligament:** The larger, thinner, and often translucent portion extending between the liver and the stomach.
*   **Hepatoduodenal ligament:** The thick, free right lateral border extending between the porta hepatis and the duodenum.

### Contents
The lesser omentum acts as a conduit for major neurovascular structures, which are primarily concentrated in its right free margin and along the lesser curvature of the stomach.

| Region | Contained Structures |
| :--- | :--- |
| **Right Free Margin (Hepatoduodenal Ligament)** | • portal triad structures: Bile duct (anteriorly to the right), Proper hepatic artery (anteriorly to the left), Hepatic portal vein (posteriorly) <br> • Lymph nodes and lymphatic vessels <br> • Hepatic plexus of autonomic nerves |
| **Along Lesser Curvature (Hepatogastric Ligament)** | • Right and left gastric vessels <br> • Gastric group of lymph nodes and lymphatics <br> • Branches from the gastric nerves (vagus) |

> **Mnemonic for structures at the right free margin (from anterior to posterior):**
> **DAV**
> **D** - Hepatic **D**ucts (Bile duct)
> **A** - Hepatic **A**rtery
> **V** - Portal **V**ein.

### Key Anatomical Relations
*   **epiploic foramen (Foramen of Winslow):** The right free margin of the lesser omentum forms the anterior boundary of the epiploic foramen, providing the only natural communication between the greater sac and the lesser sac.
*   **Lesser Sac (Omental Bursa):** The posterior layer of the lesser omentum forms a major component of the anterior wall of the lesser sac (specifically the vestibule and superior recess).

### Clinical Anatomy
*   ***Pringle Manoeuvre:*** In cases of severe hepatic trauma or uncontrolled hemorrhage, a surgeon can temporarily clamp the right free margin of the lesser omentum between the index finger and thumb (or using an atraumatic vascular clamp). This compresses the proper hepatic artery and portal vein, effectively controlling the bleeding into the liver.
*   ***Surgical Identification:*** The superior border of the lesser omentum is thin and often translucent, containing variable amounts of fat. This feature is used by surgeons to visually identify safe, avascular planes for division during abdominal procedures.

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
