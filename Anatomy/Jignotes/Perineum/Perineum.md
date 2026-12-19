---
status: pending
tags: []
subject: Anatomy
topic: Perineum
up: 742
---

# Perineum

### Definition and Location
The perineum is the diamond-shaped region located at the lower end of the trunk, situated in the interval between the two thighs. It represents the lowest division of the pelvis, lying entirely below the [[pelvic diaphragm]] (which is formed by the levator ani and coccygeus muscles) and the pelvic outlet. It houses the external genitalia and the terminal openings of the gastrointestinal and urogenital tracts.

### Boundaries of the Perineum
The boundaries of the perineum can be classified into superficial and deep boundaries. The deep boundaries correspond exactly to the margins of the pelvic outlet.

#### Superficial Boundaries
*   **Anteriorly:** The scrotum in males, and the mons pubis in females.
*   **Posteriorly:** The buttocks.
*   **On each side:** The upper part of the medial side of the thighs.

#### Deep Boundaries (Pelvic Outlet)
*   **Anteriorly:** The upper part of the pubic arch and the arcuate (inferior pubic) ligament.
*   **Posteriorly:** The tip of the coccyx.
*   **On each side (from anterior to posterior):** Conjoined ischiopubic rami, ischial tuberosities, and the sacrotuberous ligaments.

| Aspect | Superficial Boundary | Deep Boundary (Pelvic Outlet) |
| :--- | :--- | :--- |
| **Anterior** | Scrotum (male) / Mons pubis (female) | Upper pubic arch & arcuate ligament |
| **Posterior** | Buttocks | Tip of the coccyx |
| **Lateral** | Upper medial thigh | Ischiopubic rami, Ischial tuberosity, Sacrotuberous ligament |

*Mnemonic to remember the deep boundaries of the perineum (Anterior to Posterior):*
**P-A-C-I-S-C**
*   **P**ubic arch
*   **A**rcuate ligament
*   **C**onjoined ischiopubic rami
*   **I**schial tuberosity
*   **S**acrotuberous ligament
*   **C**occyx

### Divisions of the Perineum
An imaginary transverse line connecting the anterior parts of the two ischial tuberosities passes immediately anterior to the anus. This line divides the diamond-shaped perineum into two distinct triangular regions.

> [!warning] Diagram Alert
> a diamond-shaped outline of the perineum showing the anterior urogenital triangle and the posterior anal triangle separated by a transverse interischial line

#### 1. Urogenital Triangle (Anterior Region)
*   **Orientation:** Faces inferiorly and anteriorly.
*   **Boundaries:** Bounded anteriorly by the pubic symphysis, laterally by the ischiopubic rami, and posteriorly by the transverse interischial line.
*   **Contents:** It extends superficially to encompass the root of the penis and scrotum in males, and the external genitalia in females.
*   **Compartments:** The [[urogenital triangle]] is further divided into two compartments by a strong, tough fascia called the [[perineal membrane]]:
    *   **Deep perineal space:** Located above (deep to) the perineal membrane.
    *   **Superficial perineal space:** Located below (superficial to) the perineal membrane.

#### 2. Anal Triangle (Posterior Region)
*   **Orientation:** Faces inferiorly and posteriorly, angled at approximately 120° from the plane of the urogenital triangle.
*   **Boundaries:** Bounded anteriorly by the transverse interischial line, laterally by the sacrotuberous ligaments, and posteriorly by the tip of the coccyx.
*   **Contents:** Contains the terminal part of the anal canal in the midline, flanked on either side by the fat-filled ischioanal fossae. The fat within these fossae allows for the necessary expansion of the anal canal and rectum during the passage of feces.

| Feature | urogenital triangle | [[anal triangle]] |
| :--- | :--- | :--- |
| **Location** | Anterior to the interischial line | Posterior to the interischial line |
| **Orientation** | Faces inferiorly and anteriorly | Faces inferiorly and posteriorly (120° angle) |
| **Key Fascia** | Bisected by the perineal membrane | Lacks a dividing perineal membrane |
| **Major Contents** | Urethra, external genitalia, superficial/deep perineal spaces | Anal canal, anal sphincters, ischioanal fossae |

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
