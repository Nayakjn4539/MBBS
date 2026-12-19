---
status: pending
tags: []
subject: Anatomy
topic: Perineum
up: 745
---

# Deep Perineal Pouch

The deep perineal pouch (or space) is a distinct anatomical region located in the urogenital triangle of the perineum. It lies superior (deep) to the [[Perineal membrane]] and contains critical structures for urinary continence and reproduction.

### Anatomical Concepts: Traditional vs. Modern View
*   **Previous (Classical) View:** It was traditionally described as a closed, sandwich-like space containing the "urogenital diaphragm", bounded inferiorly by the perineal membrane and superiorly by a "superior fascia of the urogenital diaphragm."
*   **Present (Modern) View:** Anatomical re-evaluations confirm that the "urogenital diaphragm" does not exist. The external urethral sphincter is primarily located within the urethral wall itself. The deep perineal pouch is now understood to be a thin space that is **open superiorly** (deeply) and continuous with the pelvic cavity.

> [!warning] Diagram Alert
> Coronal section of the male and female perineum showing the boundaries and contents of the deep perineal pouch in relation to the perineal membrane and pelvic floor

### Boundaries of the Deep Perineal Pouch
*   **Superficial (Inferior) boundary:** Perineal membrane (inferior fascia of the urogenital diaphragm).
*   **Deep (Superior) boundary:** Open and continuous with the pelvic cavity and the fascia covering the inferior surface of the pelvic diaphragm (levator ani).
*   **Lateral boundaries:** Inner surfaces of the ischiopubic rami.
*   **Anterior boundary:** Thickened anterior margin of the perineal membrane (transverse perineal ligament) leaving a small gap behind the pubic symphysis.
*   **Posterior boundary:** Fusion of the perineal membrane with the deep fascial layers and the perineal body.

### Contents of the Deep Perineal Pouch

The contents of the deep perineal pouch differ significantly between males and females due to the passage of the reproductive tracts. 

| Feature/Structure | Male | Female |
| :--- | :--- | :--- |
| **Viscera (Tubes)** | Membranous urethra (the narrowest and least dilatable part of the male urethra). | Urethra and Vagina. |
| **Glands** | **Cowper's glands** (Bulbourethral glands). Their ducts pierce the perineal membrane to open into the spongy urethra. | *None.* (Note: Bartholin's/greater vestibular glands are located in the *superficial* perineal pouch in females). |
| **Musculature** | - External urethral sphincter (Rhabdosphincter) <br> - Deep transverse perinei muscle | - External urethral sphincter <br> - Sphincter urethrovaginalis <br> - Compressor urethrae <br> - Deep transverse perinei muscle |
| **Nerves** | Dorsal nerve of the penis (branch of [[Pudendal nerve]]). | Dorsal nerve of the clitoris (branch of pudendal nerve). |
| **Blood Vessels** | Internal pudendal artery and vein, artery to the bulb of the penis. | Internal pudendal artery and vein, artery to the bulb of the vestibule. |

*Mnemonic to remember the contents of the Male Deep Perineal Pouch:*
**CUSPD** (Like the cusp of a tooth)
*   **C**owper's glands (Bulbourethral glands)
*   **U**rethra (Membranous part)
*   **S**phincter urethrae (External urethral sphincter)
*   **P**udendal vessels and nerves (Internal pudendal artery/vein, Dorsal nerve of penis)
*   **D**eep transverse perinei muscle

### Muscles of the Deep Perineal Pouch and Innervation
All skeletal muscles within the deep perineal pouch are innervated by the perineal branches of the **pudendal nerve** (S2, S3, S4). 
*   **External Urethral Sphincter:** Provides voluntary control over micturition. 
*   **Deep Transverse Perineal Muscle:** Stabilizes the perineal body and supports the pelvic floor.
*   **Compressor Urethrae & Sphincter Urethrovaginalis (Females only):** Accessory sphincter muscles that function to close the urethra and the vagina, assisting in maintaining urinary continence, especially when intra-abdominal pressure rises.

### Clinical Anatomy and Applied Significance

*   **Rupture of the Membranous Urethra (Deep Extravasation of Urine):** 
    The membranous urethra is highly susceptible to rupture during pelvic fractures (e.g., straddle injuries). If the membranous urethra is torn within the deep perineal pouch, urine and blood extravasate *deep* to the perineal membrane. The fluids spread upwards into the extraperitoneal space of the pelvis, collecting around the prostate and bladder (retropubic space). This is completely different from a rupture of the bulbar urethra, which causes *superficial* extravasation into the scrotum, penis, and anterior abdominal wall.
*   **Pudendal Nerve Lesions:**
    Because the pudendal nerve innervates all the muscles of the deep perineal pouch (including the external urethral sphincter), injury or neuropathy of this nerve leads to a loss of voluntary motor control in both perineal pouches, resulting in urinary and fecal incontinence as well as perineal anesthesia.
*   **Childbirth Trauma:** 
    The perineal membrane and the muscular structures in the deep perineal pouch reinforce the anterior portion of the pelvic floor, providing critical support for the pelvic viscera. During vaginal delivery, these structures can be severely stretched, weakened, or torn, predisposing the female patient to pelvic organ prolapse (e.g., cystocele, urethrocele) or stress urinary incontinence later in life.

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
