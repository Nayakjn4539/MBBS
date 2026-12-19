---
status: pending
tags: []
subject: Physiology
topic: Female Reproductive System
up: 1030
---

# Relaxin

### Relaxin in the Female Reproductive System

Relaxin is a vital peptide hormone within the female reproductive system that primarily functions to accommodate the growing [[Human Chorionic Gonadotropin|fetus]] during pregnancy and facilitate its passage during [[parturition]] (childbirth). 

#### Sources of Secretion
Throughout different stages of the reproductive cycle and pregnancy, relaxin is synthesized and secreted by multiple tissues:
*   **[[Corpus luteum]]**: The primary source of relaxin secretion in non-pregnant females and during early pregnancy.
*   **[[Placenta Functions|Placenta]]**: Takes over as a major source of secretion as pregnancy progresses.
*   **[[Ovaries]]**: Alongside the corpus luteum, ovarian tissue secretes the hormone to aid in cervical changes.
*   **[[Uterus]]**
*   **Mammary glands**

> [!warning] Diagram Alert
> flowchart showing the sources of relaxin and its physiological target organs including the cervix, pubic symphysis, and myometrium during pregnancy and parturition

#### Key Physiological Actions
The primary physiological role of relaxin is to prepare the maternal body for childbirth by acting on the musculoskeletal and reproductive structures. 

**1. During Pregnancy (Maintenance phase):**
*   **Decreases Uterine Contractility:** Relaxin acts on the myometrium (uterine smooth muscle) to decrease its excitability and contractility. This quiescence prevents premature contractions and protects the developing fetus from premature expulsion.

**2. During Parturition (Delivery phase):**
*   **Relaxes Pelvic Joints:** It targets the cartilaginous joints of the pelvis. Specifically, it causes the relaxation of the pubic symphysis and other pelvic joints, which significantly widens the pelvic outlet to accommodate the passing fetus.
*   **Cervical Dilation:** It promotes the breakdown of collagen in the cervix, an action that softens, thins (effaces), and dilates the cervix to facilitate smooth and safe delivery.

#### Summary Table: Targets and Effects of Relaxin

| Target Organ/Structure | Primary Effect | Clinical Significance |
| :--- | :--- | :--- |
| **Myometrium** | Decreases contractility and excitability | Maintains pregnancy, prevents premature labor |
| **Pubic Symphysis** | Relaxation and softening of cartilage | Widens the pelvic outlet for fetal passage |
| **Cervix** | Softening and dilation | Facilitates the physical delivery of the fetus |

#### Mnemonic for Relaxin Functions
To easily remember the functions and sources of Relaxin, use the mnemonic **RELAX**:
*   **R**elaxes the pubic symphysis and pelvic joints
*   **E**ases delivery by softening the cervix
*   **L**owers uterine contractility (relaxes the myometrium)
*   **A**llows pelvic expansion for the fetus
*   **X**-creted by the corpus luteum, ovaries, and placenta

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
