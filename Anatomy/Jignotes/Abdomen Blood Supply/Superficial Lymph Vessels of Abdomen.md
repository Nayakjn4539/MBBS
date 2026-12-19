---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 615
---

# Superficial Lymph Vessels of Abdomen

The superficial lymphatic drainage of the anterior abdominal wall is strictly organized by a horizontal anatomical boundary. These vessels are highly concentrated in the dermis and travel through the [[superficial fascia]] to reach their respective regional lymph node basins.

#### The Watershed Line
*   The **watershed line** is an imaginary horizontal plane passing exactly through the [[umbilicus]].
*   It acts as a primary anatomical divide for the lymphatic drainage of the skin and subcutaneous tissues of the trunk. 

#### Drainage Above the Umbilicus (Supraumbilical Region)
*   Superficial lymphatic vessels from the abdominal wall *above* the level of the umbilicus course **upwards**.
*   They primarily drain into the pectoral (anterior) group of the axillary lymph nodes.
*   A smaller portion of lymph from the proximal central umbilical region may also drain medially into the parasternal (internal thoracic) lymph nodes.

#### Drainage Below the Umbilicus (Infraumbilical Region)
*   Superficial lymphatic vessels from the abdominal wall *below* the level of the umbilicus course **downwards**, frequently travelling alongside the superficial epigastric blood vessels.
*   They drain into the [[superficial inguinal lymph nodes]] located just below the inguinal ligament in the groin. This drainage is further divided:
    1.  **Upper Medial Group:** Receives lymph from the medial portion of the anterior abdominal wall below the umbilicus.
    2.  **Upper Lateral Group:** Receives lymph from the lateral portion of the infraumbilical anterior abdominal wall, as well as the flank and the lower back.

#### Summary of Superficial Lymphatic Drainage

| Region of Abdominal Wall | Direction of Lymph Flow | Primary Lymph Node Basin |
| :--- | :--- | :--- |
| **Above Umbilicus** | Upwards | Axillary lymph nodes (Pectoral group) |
| **Below Umbilicus** | Downwards | Superficial inguinal lymph nodes |

> [!warning] Diagram Alert
> Anterior abdominal wall showing the horizontal watershed line at the umbilicus, with upward arrows pointing towards the axilla and downward arrows pointing towards the groin

#### Clinical Anatomy
*   **Targeted Physical Examination:** Because lymphatic vessels rigorously respect the watershed line, the presentation of lymphadenopathy provides a roadmap for the physician. 
    *   Enlarged axillary nodes mandate a thorough examination of the supraumbilical abdominal wall, chest, and breasts.
    *   Enlarged superficial inguinal nodes necessitate a careful inspection of the infraumbilical abdominal wall, external genitalia, perineum, and lower limbs.
*   **Metastatic Spread:** While superficial lymphatics usually drain outward, severe blockages or advanced intra-abdominal malignancies can rarely cause retrograde spread to the umbilicus, manifesting as a palpable periumbilical nodule (Sister Mary Joseph nodule).

**Mnemonic to remember the watershed split:**
**A**bove the umbilicus goes to the **A**xilla. 
**B**elow the umbilicus goes **B**elow the belt (Inguinal nodes).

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
