---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Nerves
up: 601
---

# Anterior Cutaneous Nerve

### Origin and Formation
The anterior cutaneous nerves of the abdomen are **seven in number** on each side and serve as the terminal sensory branches for the anterior abdominal wall. They are derived from the anterior rami of the corresponding spinal nerves:
*   **Lower five intercostal nerves** (T7–T11).
*   **Subcostal nerve** (T12).
*   **[[iliohypogastric nerve]]** (L1).

### Anatomical Course and Relations
The course of these nerves follows a highly specific path through the layers of the abdominal wall:
1.  **Neurovascular Plane:** The nerves travel anteriorly in the neurovascular plane of the anterolateral abdominal wall, which is located between the internal oblique and transversus abdominis muscles.
2.  **Entry into the Sheath:** They pierce the posterior lamina of the internal oblique aponeurosis to enter the [[rectus sheath]].
3.  **Relation to Muscle:** Within the sheath, the nerves course posterior to the [[rectus abdominis]] muscle.
4.  **Emergence to Skin:** They pierce the rectus abdominis muscle and the anterior wall of the rectus sheath close to the anterior median plane.
5.  **Terminal Branches:** Upon reaching the subcutaneous tissue, each nerve divides into **medial and lateral branches** to supply the overlying skin of the anterior abdominal wall.

### Segmental Innervation (Dermatomes)
The cutaneous distribution of these nerves forms horizontal, overlapping bands (dermatomes) across the anterior abdomen:

| Nerve Segment | Area of Cutaneous Supply |
| :--- | :--- |
| **T7, T8, T9** | Skin of the anterior abdominal wall superior to the umbilicus. The T9 dermatome lies just proximal to the umbilicus. |
| **T10** | Skin that consistently includes the [[umbilicus]]. |
| **T11** | Skin immediately distal to the umbilicus. |
| **T12 (Subcostal)** | Skin of the distal abdomen and the inguinal region. |
| **L1 (Iliohypogastric)** | Skin of the suprapubic region, which overlaps with the T12 dermatome. |

### Clinical Anatomy and Applied Significance
*   **Referred Pain:** Visceral pain from abdominal organs is frequently referred to the specific dermatomes supplied by these anterior cutaneous nerves. For example, the pain of early appendicitis is referred to the umbilical region (supplied by the anterior cutaneous branch of T10) because the appendix is innervated by sympathetic fibers (lesser splanchnic nerve) that arise from the exact same T10 spinal segment.
*   **Rectus Abdominis Syndrome (Nerve Entrapment):** The anterior cutaneous branches can become entrapped as they penetrate the dense fascia of the rectus abdominis. This produces an area of localized numbness and painful paresthesia on the anterior abdominal wall that typically extends laterally from the anterior midline.
*   **Abdominal Incisions and Local Anesthesia:** During the surgical repair of anterior abdominal wall wounds, the T7–T12 nerves can be effectively anesthetized along the costal margin. The L1 nerve (iliohypogastric) is anesthetized by directing a needle above the anterior superior iliac spine on the spinoumbilical line.

**Mnemonic:**
To easily remember the most important abdominal dermatome landmark: *"At the belly buT-TEN, you'll find T-10!"* (The T10 anterior cutaneous nerve supplies the umbilicus).

> [!warning] Diagram Alert
> cross-section of the anterior abdominal wall showing the course of an anterior cutaneous nerve traveling from the neurovascular plane, piercing the posterior rectus sheath, passing behind the rectus abdominis, and piercing the anterior rectus sheath to supply the skin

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
