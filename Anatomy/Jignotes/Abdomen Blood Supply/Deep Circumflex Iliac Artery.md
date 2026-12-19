---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 619
---

# Deep Circumflex Iliac Artery

### Origin
The **deep circumflex iliac artery** is a significant lateral branch of the [[external iliac artery]]. It arises almost directly opposite to the origin of the inferior epigastric artery, just proximal to the inguinal ligament. 

### Course and Relations
The artery follows a distinct anatomical pathway through the lower abdominal wall and iliac region:
1. **Initial ascent:** It ascends and runs laterally towards the anterior superior iliac spine (ASIS).
2. **Under the inguinal ligament:** During this initial segment, it lies deep to the [[inguinal ligament]] and is enclosed in a fibrous sheath formed by the union of the transversalis fascia and the iliac fascia.
3. **Piercing the fascia:** Near the ASIS, it anastomoses with the local vasculature, pierces the transversalis fascia, and skirts the inner lip of the iliac crest.
4. **Muscular penetration:** Approximately halfway along the iliac crest, the artery pierces the transversus abdominis muscle.
5. **Terminal course:** It then runs in the neurovascular plane between the transversus abdominis and the internal abdominal oblique muscles, supplying the flank musculature.

> [!warning] Diagram Alert
> origin course and anastomoses of the deep circumflex iliac artery in the anterolateral abdominal wall

### Major Branches
*   **Ascending branch:** A large branch given off at the level of the anterior superior iliac spine. This branch courses vertically upwards between the internal abdominal oblique and transversus abdominis, providing the primary blood supply to these muscles.

### Anastomoses
The deep circumflex iliac artery provides an important collateral circulatory network linking the lower limb, pelvis, and anterior abdominal wall. Its connections are detailed below:

| Location | Anastomosing Arteries |
| :--- | :--- |
| **Near Anterior Superior Iliac Spine (ASIS)** | Ascending branch of the lateral circumflex femoral artery |
| **Along the Iliac Crest** | Iliolumbar artery and superior gluteal artery |
| **Via the Ascending Branch** | Lumbar arteries and inferior epigastric artery |

***

**Mnemonic to remember the Anastomoses of the Deep Circumflex Iliac Artery:**
**"LIL'S"** Network:
*   **L**umbar arteries
*   **I**nferior epigastric / **I**liolumbar artery
*   **L**ateral circumflex femoral artery (ascending branch)
*   **S**uperior gluteal artery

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
