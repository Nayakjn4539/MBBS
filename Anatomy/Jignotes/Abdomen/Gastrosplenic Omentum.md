---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 585
---

# Gastrosplenic Omentum

### Gastrosplenic Omentum (Gastrosplenic Ligament)

**Definition and Location**
The gastrosplenic omentum, more commonly referred to as the gastrosplenic ligament, is a double-layered fold of peritoneum that connects the greater curvature of the stomach to the hilum of the [[Spleen]]. It is one of the key peritoneal ligaments in the left upper quadrant of the abdomen, holding the stomach and spleen in their proper anatomical positions.

**Embryological Derivation**
*   The gastrosplenic omentum is a direct derivative of the embryonic Dorsal mesogastrium.
*   During fetal development, the spleen develops within the mesoderm of the dorsal mesogastrium. The formation and subsequent growth of the spleen divide the dorsal mesogastrium into two distinct portions: the gastrosplenic ligament (connecting the stomach to the spleen) and the lienorenal ligament (connecting the spleen to the left kidney).

**Anatomical Attachments and Relations**
*   **Anterior Attachment:** Connects to the upper part of the greater curvature and the fundus of the stomach.
*   **Posterior Attachment:** Connects to the hilum of the spleen.
*   **Peritoneal Boundaries:** It forms an important part of the left lateral boundary of the [[Lesser sac]] (omental bursa), effectively separating it from the greater sac of the peritoneal cavity.

> [!warning] Diagram Alert
> Transverse section of the abdomen showing the stomach, spleen, left kidney, and the peritoneal reflections forming the gastrosplenic and lienorenal ligaments

**Contents of the Gastrosplenic Omentum**
The two layers of the gastrosplenic omentum enclose essential neurovascular structures that supply the stomach, alongside other lymphatic tissues. 
*   **Short gastric vessels**: Usually 5 to 7 small arterial branches arising from the splenic artery (along with their corresponding veins) that course through the ligament to supply the fundus of the stomach.
*   **Left gastroepiploic artery** (Left gastro-omental vessels): A larger branch of the splenic artery that runs through the ligament to course along the greater curvature of the stomach.
*   **Lymphatic vessels and nodes**: Specifically the pancreaticosplenic lymph nodes draining the territory.
*   **Accessory Spleens (Spleniculi)**: Occasionally found within the peritoneal folds of this ligament. 

**Clinical and Surgical Significance**
*   **Splenectomy:** During the surgical removal of the spleen, the organ's two main pedicles (the gastrosplenic and lienorenal ligaments) must be carefully clamped and divided. 
*   **Risk to the Stomach:** The short gastric vessels are extremely short, keeping the stomach and spleen in very close proximity. Clamping these vessels too close to the stomach during a splenectomy carries a high risk of accidentally including the gastric wall in the ligature, which can lead to necrosis and perforation of the stomach fundus.
*   **Accessory Spleens:** When performing a splenectomy for hematological conditions (like autoimmune hemolytic anemia or idiopathic thrombocytopenic purpura), the surgeon must thoroughly explore the gastrosplenic ligament for accessory spleens. If left behind, these accessory spleens can undergo hyperplasia and cause a disease relapse. 

**Comparison of Splenic Ligaments**

| Feature | Gastrosplenic Ligament | Lienorenal (Splenorenal) Ligament |
| :--- | :--- | :--- |
| **Attachments** | Greater curvature of stomach to hilum of spleen | Hilum of spleen to anterior surface of left kidney |
| **Embryological Source** | Ventral portion of the dorsal mesogastrium | Dorsal portion of the dorsal mesogastrium |
| **Major Contents** | Short gastric vessels, left gastroepiploic vessels | Splenic artery and vein, tail of the pancreas |

**Mnemonic**
To easily remember the contents of the Gastrosplenic Ligament, just remember: **S**tomach **L**oves **G**astric **S**upply!
*   **S**hort gastric vessels
*   **L**eft **G**astroepiploic vessels
*   **S**pleniculi (accessory spleens)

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
