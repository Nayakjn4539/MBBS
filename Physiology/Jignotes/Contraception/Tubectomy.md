---
status: pending
tags: []
subject: Physiology
topic: Contraception
up: 1092
---

# Tubectomy

### Tubectomy (Female Sterilization)

Tubectomy is a highly effective, permanent method of contraception specifically designed for females. 

#### Mechanism of Action
*   **Surgical Interruption:** A segment of the [[fallopian tubes]] on both sides is surgically cut and ligated (tied off).
*   **Prevention of Fertilization:** By physically severing the fallopian tubes, the anatomical pathway is blocked, effectively preventing the spermatozoa from reaching and fertilizing the ovum, thus avoiding pregnancy.

#### Surgical Approach
*   **Techniques:** The procedure is commonly and safely performed via laparoscopy, which is a minimally invasive surgical approach.

> [!warning] Diagram Alert
> anatomical illustration of the female reproductive system demonstrating the bilateral cutting and ligation of the fallopian tubes

#### Clinical Significance and Advantages
*   **Efficacy:** It is a definitive and permanent method to avoid unwanted pregnancy.
*   **Oncological Benefit:** Undergoing a tubectomy provides an added health benefit by reducing the risk of developing [[ovarian cancer]].
*   **Reversibility:** Although it is classified under permanent methods of [[Epilation Forceps#Sterilization|sterilization]], tubectomy is also a reversible process (often requiring specialized microsurgery to reconnect the tubes, depending on the surgical method initially used).

#### Comparison of Permanent Contraceptive Methods

| Feature | Tubectomy | [[Vasectomy]] |
| :--- | :--- | :--- |
| **Target Sex** | Female | Male |
| **Target Structure** | Fallopian tubes | Vas deferens |
| **Mechanism** | Segment is cut and ligated bilaterally | Segment is cut and ligated bilaterally |
| **Reversibility** | Yes, it is a reversible process | Yes, it is a reversible process |
| **Surgical Approach** | Can be performed via laparoscopy | Can be performed via laparoscopy |
| **Specific Outcomes** | Reduces risk of ovarian cancer | 50% of individuals develop antisperm antibodies; no effect on [[spermatogenesis]] or sexual desire |

#### Mnemonic for Tubectomy
Remember the acronym **TUBE**:
*   **T** – **Tubes** (fallopian tubes) are cut and ligated.
*   **U** – **Unwanted** pregnancy is permanently avoided.
*   **B** – **Bilateral** procedure (must be done on both sides to be effective).
*   **E** – **Endoscopic** techniques like laparoscopy are commonly used.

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
