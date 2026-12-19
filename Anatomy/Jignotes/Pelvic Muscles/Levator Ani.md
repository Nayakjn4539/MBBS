---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Muscles
up: 686
---

# Levator Ani

### Levator Ani Muscle

The **levator ani** is a broad, thin, gutter-shaped muscular sheet that forms the major portion of the [[Pelvic diaphragm]]. Along with the coccygeus muscle, it separates the pelvic cavity above from the perineum below and plays a crucial role in supporting the pelvic viscera.

> [!warning] Diagram Alert
> superior view of the female pelvic floor showing the origin insertion and parts of the levator ani muscle

#### Origin
The levator ani has a continuous linear origin from the lateral pelvic wall. From anterior to posterior, it arises from:
*   The posterior surface of the body of the pubis.
*   The **tendinous arch of the pelvic fascia** (a thickened band of the obturator internus fascia).
*   The pelvic surface of the ischial spine.

#### Insertion
The muscle fibers course downwards, backwards, and medially to insert into the midline structures. From anterior to posterior, the insertion points are:
*   The [[Perineal body]] (central tendon of the perineum).
*   The walls of the prostate (in males) or vagina (in females), and the anal canal.
*   The Anococcygeal ligament (a fibrous band stretching from the anorectal junction to the coccyx).
*   The lateral margins of the coccyx.

#### Parts of Levator Ani
The levator ani is anatomically and functionally subdivided into three main parts based on their attachments and the pelvic viscera they relate to. 

| Muscle Part | Features and Modifications |
| :--- | :--- |
| **Pubococcygeus** | The main, thickest, and most anterior part. It arises from the pubis and passes posteriorly. It has several highly specialized medial modifications depending on the sex of the individual. |
| **Puborectalis** | A thicker, medial muscular sling of the pubococcygeus that loops behind the anorectal junction. It is the **primary muscle of continence** and maintains the anorectal angle. |
| **Iliococcygeus** | The posterolateral, thinner part. It arises primarily from the posterior half of the tendinous arch and the ischial spine, inserting into the anococcygeal ligament and the coccyx. |

*Specific Modifications of Pubococcygeus:*
1.  **Puboprostaticus / Levator prostatae (in males):** Fibers that sling around and support the prostate.
2.  **Pubovaginalis (in females):** Fibers that surround the vagina, acting as a sphincter to the vaginal opening.
3.  **Pubourethralis:** Fibers supporting the urethra.

*Mnemonic for the parts of Levator Ani:*
**PIP** keeps the pelvis from leaking!
*   **P**ubococcygeus
*   **I**liococcygeus
*   **P**uborectalis

#### Nerve Supply
The levator ani possesses a dual innervation mechanism (somatic):
1.  Direct somatic branches from the **anterior rami of the 4th sacral nerve (S4)** (entering the pelvic surface).
2.  The **inferior rectal nerve**, a branch of the [[Pudendal nerve]] (S2, S3, S4), supplying the perineal surface of the muscle.

#### Actions and Functions
*   **Support:** It is the principal support for the pelvic viscera, effectively resisting downward thrusts caused by increases in intra-abdominal pressure.
*   **Sphincteric Action:** The puborectalis forms a U-shaped sling around the anorectal junction, pulling it forward to maintain the anorectal flexure. This prevents the descent of feces.
*   **Continence:** The pubovaginalis, puboprostaticus, and pubourethralis act as secondary sphincters for the vagina, prostate, and urethra.
*   **Respiration and Pressure:** It acts in tandem with the anterior abdominal wall muscles and the respiratory diaphragm. It contracts to raise intra-abdominal pressure (useful during coughing, sneezing, lifting, and defecation). 
*   **Childbirth:** During parturition, the shape and tone of the levator ani guide the fetal head into the anteroposterior diameter of the pelvic outlet.

#### Clinical Anatomy
*   **Pelvic Floor Injury:** The levator ani and the perineal body are highly vulnerable to stretching and tearing during complicated or multiparous vaginal deliveries. 
*   **Pelvic Organ Prolapse:** If the perineal body is torn and not repaired efficiently, the contraction of the anterior fibers of the levator ani increases the normal urogenital gap instead of closing it. This structural failure leads to the prolapse of the uterus, bladder (cystocele), or rectum (rectocele).
*   **Fecal and Urinary Incontinence:** Damage to the puborectalis or its nerve supply (via stretch injury to the pudendal nerve during labor) directly compromises the anorectal angle and sphincter mechanisms, leading to stress incontinence.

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
