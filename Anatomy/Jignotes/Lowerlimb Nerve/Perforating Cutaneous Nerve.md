---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 865
---

# Perforating Cutaneous Nerve

**Origin and Root Value**
*   The perforating cutaneous nerve is a sensory branch that originates from the [[sacral plexus]].
*   The typical root value is from the posterior aspects of the ventral rami of the second and third sacral spinal nerves (**S2, S3**).
*   Some anatomical texts and variations also trace its root value to the **S3, S4** segments.

**Anatomical Course**
*   Arising from the sacral plexus in the pelvis, the nerve courses posteriorly.
*   It characteristically pierces the [[sacrotuberous ligament]] to exit the pelvic cavity.
*   After passing through the ligament, it curves around the inferior border of the [[gluteus maximus]] muscle.
*   It becomes superficial by appearing at the lower border of the gluteus maximus, located in the posterior part of the ischioanal fossa.

**Area of Distribution**
*   **Cutaneous Supply:** The nerve is exclusively sensory and supplies a small area of the skin over the inferomedial aspect of the gluteus maximus (the lower medial gluteal region). 

**Anatomical Variations**
The nerve is highly variable and may present with the following anomalies:
*   **Different Origin:** It may arise directly from the pudendal nerve instead of forming as an independent branch from the sacral plexus.
*   **Absence:** The nerve can be completely absent.
*   **Compensatory Supply:** When the nerve is absent, its cutaneous territory is typically replaced by branches from the posterior femoral cutaneous nerve, or by small branches from the ventral rami of S3 and S4, or S4 and S5.

### Summary of the Perforating Cutaneous Nerve

| Feature | Description |
| :--- | :--- |
| **Nerve Type** | Sensory |
| **Origin** | Sacral plexus |
| **Root Value** | S2, S3 (occasionally S3, S4) |
| **Structure Pierced** | Sacrotuberous ligament |
| **Innervation Territory** | Skin over the inferomedial aspect of the gluteus maximus |

> [!warning] Diagram Alert
> schematic drawing showing the origin of the perforating cutaneous nerve from the sacral plexus piercing the sacrotuberous ligament to supply the skin of the inferomedial gluteal region

**Mnemonic**
To remember the key structural relationships of the nerve, think of **"PCS"**:
*   **P**erforating Cutaneous Nerve
*   **C**urves around the inferior border of the gluteus maximus
*   **S**acrotuberous ligament is pierced by **S**2-**S**3 roots.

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
