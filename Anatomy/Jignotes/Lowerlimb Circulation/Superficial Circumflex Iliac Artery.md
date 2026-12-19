---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 829
---

# Superficial Circumflex Iliac Artery

**Origin**
* The superficial circumflex iliac artery is one of the three superficial branches of the [[femoral artery]].
* It arises within the [[femoral triangle]], immediately below the inguinal ligament.

**Course and Relations**
* Upon originating from the femoral artery, it pierces the fascia lata (often through the cribriform fascia at the saphenous opening).
* It then courses laterally and upwards, running parallel to the inguinal ligament.
* The artery travels toward the anterior superior iliac spine and the iliac crest.
* It is accompanied by its corresponding venous counterpart, the superficial circumflex iliac vein, which typically drains into the great saphenous vein just before it enters the femoral vein.

**Area of Distribution**
* **Skin and Superficial Fascia:** It primarily supplies the skin and superficial fascia overlying the iliac crest.
* **Abdominal Wall:** It contributes to the arterial supply of the superficial tissues of the lower lateral quadrant of the anterior abdominal wall.
* **Lymph Nodes:** It provides vascular supply to the adjacent superficial inguinal lymph nodes situated in the upper thigh.

**Anastomoses and Clinical Importance**
* **Collateral Circulation:** The superficial circumflex iliac artery plays an important role in establishing collateral circulation in the event of proximal femoral artery occlusion. 
* It forms a rich anastomotic network with the deep circumflex iliac artery (a branch of the external iliac artery), the lateral circumflex femoral artery (a branch of the profunda femoris artery), and the superior gluteal artery (a branch of the internal iliac artery).
* **Reconstructive Surgery:** Clinically, this artery is highly significant in plastic surgery as it forms the vascular pedicle for the groin flap (Superficial Circumflex Iliac Artery flap), which is frequently used for reconstructing soft tissue defects.

> [!warning] Diagram Alert
> branches of the femoral artery in the femoral triangle showing the superficial circumflex iliac artery

**Summary of the Superficial Circumflex Iliac Artery**

| Feature | Description |
| :--- | :--- |
| **Source Vessel** | Superficial branch of the femoral artery |
| **Course** | Travels laterally and upwards parallel to the inguinal ligament, |
| **Tissues Supplied** | Skin and fascia over the iliac crest and lower anterolateral abdominal wall, |
| **Major Anastomoses** | Deep circumflex iliac, lateral circumflex femoral, and gluteal arteries |

**Mnemonic**
To easily remember the three superficial branches of the femoral artery in the femoral triangle, remember the **"3 S's of the Groin"**:
*   **S**uperficial circumflex iliac artery
*   **S**uperficial epigastric artery
*   **S**uperficial external pudendal artery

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
