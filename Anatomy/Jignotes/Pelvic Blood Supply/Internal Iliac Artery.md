---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Blood Supply
up: 709
---
# Internal Iliac Artery

**Origin and Course:**
*   The internal iliac artery is the smaller terminal branch of the Common iliac artery. 
*   It is a short, thick vessel measuring approximately 3.75 to 4 cm in length.
*   It begins anterior to the [[Sacroiliac joint]] at the level of the lumbosacral intervertebral disc (between L5 and S1).
*   It descends posteriorly to the superior margin of the Greater sciatic foramen, where it terminates by dividing into an **anterior division** and a **posterior division**.

**Fetal vs. Adult Significance:**
*   In the fetus, the internal iliac artery is twice the size of the external iliac artery because it transmits deoxygenated blood to the placenta via the umbilical artery.
*   After birth, the proximal portion of the umbilical artery persists as the **superior vesical artery**, while the distal portion obliterates and degenerates into a fibrous cord known as the **medial umbilical ligament**.

**Areas Supplied:**
The internal iliac artery provides the principal blood supply to:
1. Most pelvic viscera (except those supplied by the superior rectal, ovarian, and median sacral arteries).
2. The perineum and external genitalia.
3. The greater part of the gluteal region and the back of the thigh.
4. The iliac fossa.

> [!warning] Diagram Alert
> Course, anatomical relations, and branches of the internal iliac artery showing its anterior and posterior divisions in the pelvic cavity

### Anatomical Relations

| Aspect | Structures Related |
| :--- | :--- |
| **Anterior** | The ureter. In females: the ovary and the distal (lateral) end of the uterine tube. |
| **Posterior** | Internal iliac vein, lumbosacral trunk, and the sacroiliac joint. |
| **Lateral** | External iliac vessels (vein and artery), obturator nerve, and the psoas major muscle. |
| **Medial** | Parietal peritoneum, tributaries of the internal iliac vein. (This separates the artery from the terminal ileum on the right, and the sigmoid colon on the left). |

### Branches of the Anterior Division
The anterior division continues in the same line towards the ischial spine and primarily supplies the pelvic organs, perineum, and gluteal region. It gives off **6 branches in males** and **7 branches in females** (due to the addition of the uterine artery and the replacement of the inferior vesical with the vaginal artery). 

#### Parietal Branches
*   **Inferior Gluteal Artery:** The largest branch of the anterior division and the axial artery of the lower limb. It runs downwards in front of the sacral plexus and piriformis, leaving the pelvis through the lower part of the greater sciatic foramen to chiefly supply the buttock and the back of the thigh.
*   **Obturator Artery:** Runs anteroinferiorly on the lateral pelvic wall along the obturator fascia, below the obturator nerve and above the obturator vein. It passes through the obturator foramen to leave the pelvis and enter the thigh, providing iliac, vesical, and pubic branches.
*   **[[Internal pudendal artery]]:** The smaller terminal branch of the anterior division. It leaves the pelvis through the greater sciatic foramen, hooks around the posterior aspect of the ischial spine, and enters the perineum via the lesser sciatic foramen to supply the perineum and external genitalia. 

#### Visceral Branches
*   **Superior Vesical Artery:** The proximal 2.5 cm represents the persistent part of the fetal umbilical artery. It supplies the upper part of the urinary bladder and the distal end of the ureter. In males, it also gives off the artery to the ductus deferens.
*   **Inferior Vesical Artery (Males only):** Supplies the trigone of the bladder, prostate, seminal vesicles, and the lower part of the ureter.
*   **Vaginal Artery (Females only):** Corresponds to the inferior vesical artery in males. It supplies the vagina, the bulb of the vestibule, the base of the urinary bladder, and the adjacent part of the rectum.
*   **Middle Rectal (Anorectal) Artery:** Often absent or small. It supplies the muscle coats of the lower rectum. In males, most of its blood goes to the prostate and seminal vesicles.
*   **Uterine Artery (Females only):** A large, tortuous artery running inferomedially within the cardinal ligament. It famously crosses *anterior and superior* to the ureter (approx. 2 cm lateral to the cervix) to supply the uterus, vagina, cervix, and fallopian tube. *(Clinical Pearl: "Water under the bridge" — the ureter runs under the uterine artery).*

### Branches of the Posterior Division
The posterior division passes backward to the greater sciatic foramen and exclusively supplies the musculoskeletal structures of the pelvic wall, iliac fossa, and gluteal region.

*   **Iliolumbar Artery:** Ascends laterally, anterior to the sacroiliac joint and lumbosacral trunk. Behind the psoas major, it divides into a **lumbar branch** (supplying psoas major, quadratus lumborum, erector spinae, and cauda equina) and an **iliac branch** (supplying the iliacus and anastomosing around the iliac crest).
*   **Lateral Sacral Arteries:** Usually two in number (superior and inferior). They pass medially into the anterior sacral foramina to supply the spinal meninges and sacral nerve roots.
*   **Superior Gluteal Artery:** The largest branch of the posterior division. It leaves the pelvis through the greater sciatic foramen *above* the piriformis muscle to supply the gluteal muscles and the hip joint.

### Mnemonics for Recall

To easily remember the 3 branches of the **Posterior Division**, use the mnemonic **PILS**:
*   **P**osterior division = 
*   **I**liolumbar
*   **L**ateral sacral
*   **S**uperior gluteal

To remember the branches of the **Internal Iliac Artery** as a whole, use the fun mnemonic **I L**ove **G**oing **P**laces **I**n **M**y **V**ery **O**wn **U**FO:
*   **I**liolumbar
*   **L**ateral sacral
*   **G**luteal (Superior and Inferior)
*   **P**udendal (Internal)
*   **I**nferior vesical (Vaginal in females)
*   **M**iddle rectal
*   **V**esical (Superior)
*   **O**bturator
*   **U**terine (in females)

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
