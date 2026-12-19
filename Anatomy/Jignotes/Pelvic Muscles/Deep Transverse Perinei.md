---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Muscles
up: 694
---

# Deep Transverse Perinei

### Deep Transverse Perinei Muscle

The **deep transverse perinei** (or deep transverse perineal muscle) is a paired, horizontally disposed striated muscle located in the urogenital triangle of the perineum. It constitutes a vital part of the pelvic floor and plays a significant role in providing structural support to the pelvic viscera.

#### Location and Compartment
*   **Compartment:** It is situated within the [[deep perineal pouch]] (deep perineal space).
*   **Spatial Orientation:** It is a posteriorly placed muscle within the deep pouch, located just posterior to the external urethral sphincter (sphincter urethrae) and superior (deep) to the [[perineal membrane]].

#### Muscle Attachments, Nerve Supply, and Action

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the inner (medial) surface of the ischiopubic ramus and the ischial tuberosity. |
| **Insertion** | The muscle fibers run transversely and medially to insert into the [[perineal body]] (the central tendon of the perineum), where they interlace with the fibers of the corresponding muscle from the opposite side. |
| **Nerve Supply** | Innervated by the [[Pudendal nerve]] (S2, S3, S4), specifically its perineal branches. |
| **Action** | Fixes and stabilizes the perineal body, thereby supporting the pelvic floor and assisting in the support of the abdominopelvic viscera. |

#### Anatomical Relations
*   **Inferiorly (Superficially):** Bounded by the perineal membrane, which separates it from the superficial perineal pouch. 
*   **Superiorly (Deep):** Related to the superior fascia of the urogenital diaphragm and the levator ani muscle (pelvic diaphragm).
*   **Anteriorly:** Closely related to the external urethral sphincter (compressor urethrae and sphincter urethrovaginalis in females).
*   **Medially:** Converges at the midline to fuse with other perineal muscles at the perineal body. 

> [!warning] Diagram Alert
> coronal section of the male and female perineum showing the deep perineal pouch, perineal membrane, and the deep transverse perinei muscle

#### Clinical Anatomy
*   **Childbirth and Pelvic Floor Trauma:** Along with other muscles attaching to the perineal body, the deep transverse perinei is susceptible to overstretching or tearing during vaginal delivery. If the perineal body is disrupted and not repaired adequately, the loss of support from this muscle contributes to the prolapse of pelvic organs (e.g., uterine, vaginal, or rectal prolapse).
*   **Pudendal Nerve Lesions:** Because all muscles within the deep perineal pouch are supplied by the pudendal nerve, any compression, injury, or anesthetic block (pudendal nerve block) directed at this nerve will result in motor loss and relaxation of the deep transverse perinei, alongside a loss of voluntary urethral sphincter control. 

#### Mnemonic
To remember the key characteristics of the **DTP** (Deep Transverse Perinei):
*   **D**eep perineal pouch resident 
*   **T**ies the ischiopubic rami to the midline
*   **P**rotects and fixes the Perineal body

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
