---
status: pending
tags: []
subject: Anatomy
topic: Perineum
up: 747
---
# Urogenital Diaphragm

### Concept and Paradigm Shift

The concept of the **Urogenital Diaphragm** has undergone a major paradigm shift in modern anatomical understanding. 

*   **Historical View:** It was previously described as a triangular, trilaminar, musculofascial sheet spanning the anterior pelvic outlet. It was thought to consist of a layer of muscle (sphincter urethrae and deep transverse perinei) sandwiched between a "superior fascia" and an "inferior fascia of the urogenital diaphragm" (the [[Perineal membrane]]). 
*   **Modern View:** Detailed histological studies have proven that **a true urogenital diaphragm does not exist**. The external urethral sphincter is not a flat sheet of muscle outside the urethra; instead, the Urethral sphincter mechanism is built directly into the wall of the urethra itself. The space superior to the perineal membrane is thin and actually open above, directly communicating with the pelvic floor. 

Because the term is still widely referenced in classical textbooks and examinations, it is essential to understand both the historical definition and the modern anatomical reality.

> [!warning] Diagram Alert
> coronal section of the male and female pelvic floor showing the perineal membrane deep perineal pouch and urethral sphincter mechanism replacing the old concept of the urogenital diaphragm

---

### The Urogenital Region & The Perineal Membrane

The urogenital diaphragm was traditionally located in the anterior subdivision of the Perineum, known as the [[Urogenital triangle]]. Today, the defining landmark of this region is the **perineal membrane**.

*   **Definition:** A thick, triangular fibrous sheet (formerly called the inferior fascia of the urogenital diaphragm).
*   **Attachments:** 
    *   *Laterally:* Attached to the periosteum of the ischiopubic rami.
    *   *Anteriorly (Apex):* Attached to the arcuate ligament of the pubis. The thickened anterior margin is known as the transverse perineal ligament.
    *   *Posteriorly:* Fuses with the deep parts of the perineal body and is continuous with the fascia over the deep transverse perinei muscles.
*   **Function:** It divides the urogenital region into a **superficial perineal space** (below the membrane) and a Deep perineal space (above the membrane), providing a foundational anchor for the external genitalia.

---

### Comparison: Historical vs. Modern Understanding

| Feature | Historical View (Urogenital Diaphragm) | Modern View (Deep Perineal Space) |
| :--- | :--- | :--- |
| **Structure** | A closed, trilaminar "sandwich" | An open space superior to the perineal membrane |
| **Superior Boundary** | Superior fascia of the urogenital diaphragm | Open above; bounded by the endopelvic fascia of the pelvic floor |
| **Inferior Boundary** | Inferior fascia of the urogenital diaphragm | Perineal membrane |
| **Urethral Sphincter** | A flat muscle sheet spanning between the ischiopubic rami | A vertically oriented cylinder of muscle located *within* the urethral wall |

---

### Contents of the Deep Perineal Space

While the urogenital diaphragm is an outdated concept, the muscles and structures previously assigned to it are now accurately described as residing in the **deep perineal space** (or pouch). 

#### 1. Muscles
These muscles do not form a true diaphragmatic sheet, but they contribute to urinary continence and support of the pelvic viscera. They are entirely innervated by the **pudendal nerve**.
*   **In Males:**
    *   **Deep transversus perinei:** Mainly skeletal muscle stabilizing the perineal body.
    *   **Distal urethral sphincter (Sphincter urethrae):** Located within the wall of the membranous urethra. 
*   **In Females:**
    *   **Deep transversus perinei** 
    *   **Sphincter urethrae**
    *   **Compressor urethrae:** Fibres that arch anterior to the urethra.
    *   **Sphincter urethrovaginalis:** Fibres that encircle both the urethra and vagina.

> **Mnemonic:** To remember the muscles in the female deep perineal pouch, use **"Some Cats Do Sing"**:
> **S**phincter urethrae
> **C**ompressor urethrae
> **D**eep transverse perinei
> **S**phincter urethrovaginalis

#### 2. Glands
*   **Bulbourethral (Cowper's) glands:** Present **only in males** within the deep perineal space. (Note: The female equivalent, the greater vestibular/Bartholin's glands, are located in the *superficial* perineal space).

#### 3. Nerves and Vessels
*   Dorsal nerve of the penis/clitoris.
*   Muscular branches from the perineal nerve.
*   Artery of the penis/clitoris and the stems of its branches (artery to the bulb, urethral artery, deep and dorsal arteries).

---

### Clinical Anatomy & Applied Significance

*   **Perineal Tears (Childbirth):** The structures of the deep perineal space and the perineal membrane support the pelvic floor. During vaginal delivery, these structures (especially the perineal body) can tear, compromising the support of pelvic viscera and potentially leading to uterine or vaginal prolapse.
*   **Extravasation of Urine:** 
    *   If the **membranous urethra** (which traverses the deep perineal space) is ruptured, urine extravasates *deep* into the extraperitoneal space of the pelvis around the prostate and bladder. 
    *   If the **spongy urethra** is ruptured *below* the perineal membrane, urine collects in the superficial perineal pouch and can spread to the scrotum, penis, and lower anterior abdominal wall, but is prevented from moving deep into the pelvis by the intact perineal membrane.
*   **Pudendal Nerve Block:** To achieve anesthesia of the perineum (including the deep perineal muscles previously attributed to the urogenital diaphragm) during childbirth or minor surgery, local anesthetic is injected around the pudendal nerve as it crosses the ischial spine.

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
