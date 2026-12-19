---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Bones
up: 683
---

# Types of Pelvis

### Morphological Classification of the Pelvis

Based on anatomical and radiological data, the bony pelvis is morphologically classified into four main types. Out of these, only the gynaecoid pelvis permits a normal vaginal delivery of a child, while the other three represent different types of contracted pelvis that can complicate childbirth. 

**Mnemonic:** To easily remember the four types of pelvis, use the acronym **GAAP**:
*   **G**ynaecoid
*   **A**ndroid
*   **A**nthropoid
*   **P**latypelloid

> [!warning] Diagram Alert
> shapes of the pelvic inlet comparing gynaecoid, android, anthropoid, and platypelloid types

#### 1. Gynaecoid Pelvis (Normal Female Pelvis)
*   **Incidence:** Approximately 41.4% of females.
*   **Pelvic inlet:** Round or slightly ovoid in shape.
*   **Transverse Diameter:** Placed well forward from the sacrum.
*   **Side Walls:** More vertical compared to the android pelvis.
*   **Clinical Significance:** This is the most favorable pelvis type for childbirth, permitting normal delivery.

#### 2. Android Pelvis (Male-Type Pelvis)
*   **Incidence:** Approximately 32.5%.
*   **Morphology:** Closely resembles the standard male pelvis.
*   **Pelvic Inlet:** Triangular in shape.
*   **Transverse Diameter:** The greatest transverse diameter is placed much nearer to the sacral promontory.
*   **Notches & Angles:** Features a narrower subpubic angle and narrower greater sciatic notches.
*   **Pelvic cavity & Outlet:** The cavity is funnel-shaped, and the pelvic outlet is reduced in all its diameters.

#### 3. Anthropoid Pelvis
*   **Incidence:** Approximately 23.5%.
*   **Morphology:** Shows a strong resemblance to the pelvis of anthropoid apes. It typically has a long anteroposterior diameter and a relatively narrow transverse diameter.

#### 4. Platypelloid Pelvis (Flat Pelvis)
*   **Incidence:** The rarest type, occurring in only about 2.6% of women.
*   **Morphology:** Somewhat opposite to the anthropoid pelvis, characterized by a flattened shape with a wide transverse diameter and a very short anteroposterior diameter.

### Sex Differences in the Pelvis (Male vs. Female)

The most marked differences between the male and female pelvis arise from the adaptation of the female pelvis for childbearing. Males typically have stronger muscles, thicker bones, and more prominent bony markings, while the female pelvis is broader and more capacious. 

| Feature | Male Pelvis | Female Pelvis |
| :--- | :--- | :--- |
| **False Pelvis** | Deep | Shallow |
| **Pelvic Inlet** | Heart-shaped (due to forward jutting of the sacral promontory) | Transversely oval |
| **Pelvic Cavity** | Smaller and deeper; resembles a long segment of a short cone | Roomier and shallower; resembles a short segment of a long cone |
| **Pelvic outlet** | Smaller, with inverted ischial tuberosities | Bigger, with everted ischial tuberosities |
| **Subpubic Angle** | Narrower (50°–60°) | Wider (80°–85°) |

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
