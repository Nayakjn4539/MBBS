---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Nerves
up: 602
---
# Lateral Cutaneous Branches

### Lateral Cutaneous Branches of the Abdomen

The lateral cutaneous branches of the abdominal region primarily arise from the ventral rami of the lower thoracic spinal nerves and the upper lumbar nerves. They provide sensory innervation to the skin of the lateral abdominal wall, flanks, and the upper gluteal and anterolateral thigh regions.

#### 1. Lateral Cutaneous Branches of Lower Intercostal Nerves (T7–T11)
*   **Origin:** Ventral rami of spinal nerves T7–T11.
*   **Course:** These branches emerge from the intercostal spaces along the mid-axillary line. 
*   **Divisions:** Upon piercing the intercostal and lateral abdominal musculature, each nerve divides into:
    *   *Anterior branches:* Curve forward to supply the skin of the lateral and anterolateral abdominal wall.
    *   *Posterior branches:* Curve backward to supply the skin over the lateral aspect of the back (latissimus dorsi region).

#### 2. Lateral Cutaneous Branch of the [[Subcostal Nerve]] (T12)
*   **Origin:** Ventral ramus of the twelfth thoracic spinal nerve (T12).
*   **Course:** 
    *   It pierces the internal and external abdominal oblique muscles, supplying the lowest muscular slip of the external oblique.
    *   It crosses the iliac crest approximately 5 cm posterior to the anterior superior iliac spine.
*   **Distribution:** Descends to supply the skin covering the upper anterior portion of the gluteal region.

#### 3. [[Lateral Cutaneous Nerve of Thigh]] (L2, L3)
*   **Origin:** Dorsal divisions of the ventral rami of L2 and L3 segments (a direct branch of the lumbar plexus).
*   **Course in the Abdomen:** It emerges from the lateral border of the psoas major muscle, crosses the iliacus muscle obliquely toward the anterior superior iliac spine, and enters the thigh by passing just behind the lateral end of the [[inguinal ligament]].
*   **Divisions:**
    *   *Anterior branch:* Supplies the skin on the anterolateral aspect of the thigh down to the knee.
    *   *Posterior branch:* Supplies the skin over the lateral aspect of the greater trochanter and the anterior part of the gluteal region.
*   **Clinical Anatomy:** If this nerve becomes compressed or entrapped as it pierces the inguinal ligament or fascia lata, it causes a condition known as **[[meralgia paraesthetica]]**. This presents as pain, tingling, numbness, and anesthesia over the anterolateral aspect of the thigh.

#### 4. Lateral Cutaneous Branch of the Iliohypogastric Nerve (L1)
*   **Origin:** Ventral ramus of L1 (lumbar plexus).
*   **Course:** Pierces the internal and external oblique muscles above the iliac crest.
*   **Distribution:** Descends over the lateral aspect of the iliac crest to supply the skin of the upper lateral gluteal region, situated just posterior to the territory of the lateral cutaneous branch of the subcostal nerve.

---

### Summary of Lateral Cutaneous Innervation 

| Nerve Branch | Spinal Root Value | Cutaneous Distribution Area |
| :--- | :--- | :--- |
| **Lower Intercostal (Lateral Cutaneous)** | T7 – T11 | Lateral side of the abdomen and back |
| **Subcostal (Lateral Cutaneous)** | T12 | Upper anterior part of the gluteal region |
| **Iliohypogastric (Lateral Cutaneous)** | L1 | Upper lateral part of the gluteal region |
| **Lateral Cutaneous Nerve of Thigh** | L2, L3 | Anterolateral thigh and anterior gluteal region |

> [!warning] Diagram Alert
> Lateral view of the human trunk and upper thigh demonstrating the cutaneous innervation territories (dermatomes) of the lateral cutaneous branches of T7-T12, L1, and the lateral cutaneous nerve of the thigh.

### Mnemonic
To remember the nerves contributing to the lateral cutaneous supply from the lower abdomen down to the lateral thigh/gluteal region, remember **"In Summer I Lounge"**:
*   **I**ntercostals (T7-T11)
*   **S**ubcostal (T12)
*   **I**liohypogastric (L1)
*   **L**ateral cutaneous nerve of thigh (L2, L3)

---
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
