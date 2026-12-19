---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 862
---

# Lateral cutaneous Branch of Subcostal Nerve

### Lateral Cutaneous Branch of the Subcostal Nerve (T12)

#### Origin and Root Value
*   **Source Nerve:** It is a major branch of the [[Subcostal nerve]], which is the ventral (anterior) primary ramus of the **twelfth thoracic spinal nerve (T12)**.
*   **Root Value:** T12 spinal segment.

#### Anatomical Course 
*   **Intramuscular Passage:** The lateral cutaneous branch arises from the subcostal nerve in the lower abdominal wall. It pierces the internal abdominal oblique and external abdominal oblique muscles.
*   **Bony Landmarks:** After piercing the abdominal musculature, it descends and crosses over the Iliac crest. This crossing typically occurs approximately **5 cm posterior** to the anterior superior iliac spine (ASIS).
*   **Descent:** It then travels distally into the superficial fascia of the lower limb, specifically targeting the upper lateral and anterior portions of the buttock.

#### Area of Distribution
*   **Cutaneous Supply:** It provides sensory innervation to the skin covering the upper and anterior aspect of the Gluteal region.
*   **Distal Extent:** Some of the terminal nerve fibers can descend as far distally as the Greater trochanter of the femur.

| Feature | Description |
| :--- | :--- |
| **Parent Nerve** | Subcostal nerve (Ventral ramus of T12) |
| **Muscles Pierced** | Internal and external abdominal obliques |
| **Key Bony Landmark** | Crosses the iliac crest (~5 cm behind ASIS) |
| **Sensory Territory** | Skin of the upper anterior gluteal region down to the greater trochanter |

#### Clinical Anatomy and Surgical Significance
*   **Transversalis Fascia Plane (TFP) Block:** Regional anesthesia techniques, such as the TFP block, target the subcostal nerve and its branches (along with the iliohypogastric nerve). Blocking the inferior branches of the subcostal nerve here can provide excellent analgesic coverage for **proximal surgical incisions used in hip surgery**.
*   **Iliac Crest Bone Grafting:** Because this nerve crosses over the iliac crest close to the ASIS, surgical procedures harvesting bone grafts from the anterior iliac crest carry a risk of iatrogenic injury to this nerve, which can result in localized numbness or neuropathic pain over the anterolateral gluteal area.

> [!warning] Diagram Alert
> Cutaneous innervation of the gluteal region highlighting the lateral cutaneous branch of the subcostal nerve crossing the iliac crest

***Mnemonic***
To remember the distal extent of the T12 lateral cutaneous branch:
**"T-12 Touches the Trochanter"** 
*(Reminds you that the lateral cutaneous branch of the subcostal nerve reaches as far down as the greater trochanter of the femur).*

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
