---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Muscles
up: 688
---

# Pelvic Diaphragm

The pelvic diaphragm is a broad, muscular, and gutter-shaped (or hammock-like) sheet of variable thickness that forms the major portion of the pelvic floor. It forms a functional and structural partition, separating the pelvic cavity above from the perineum below.

#### Key Structural Features
*   **Shape and Slant:** It resembles a hammock or a funnel, sloping downwards and backwards from either side of the pelvic walls towards the median plane.
*   **Midline Gaps:** The muscles of the two sides converge in the midline but leave a gap anteriorly (the urogenital hiatus) for the passage of the urethra and the vagina (in females), and a central/posterior gap for the passage of the anal canal.

#### Muscles of the Pelvic Diaphragm
The pelvic diaphragm is formed by two main paired muscles, which are considered one continuous morphological entity:
1.  **[[Levator ani]]** (anterior and major part)
2.  **[[Coccygeus]]** or Ischiococcygeus (posterior and smaller part)

---

### Muscle Anatomy and Attachments

| Muscle | Origin | Insertion | Nerve Supply | Actions |
| :--- | :--- | :--- | :--- | :--- |
| **Levator Ani** | Linear continuous origin from:<br>1. Pelvic surface of the body of the pubis.<br>2. Tendinous arch of the obturator fascia (white line).<br>3. Ischial spine. | Fibres slope downwards and backwards to insert into:<br>1. [[Perineal body]].<br>2. Walls of the prostate, vagina, rectum, and anal canal.<br>3. Anococcygeal ligament.<br>4. Coccyx. | Ventral rami of S3, S4, and the perineal branch of the pudendal nerve. | Supports pelvic viscera; resists rises in intra-abdominal pressure; acts as a sphincter for the anorectal junction and vagina; relaxes during urination and defecation. |
| **Coccygeus (Ischiococcygeus)** | Ischial spine (It sits perfectly aligned with the sacrospinous ligament, which is its degenerated aponeurotic part). | Lateral margins of the lower sacrum and the coccyx. | Ventral rami of S4, S5. | Assists the levator ani in supporting the pelvic floor; pulls the coccyx forward after defecation. |

---

### Subdivisions of the Levator Ani
The levator ani is a complex muscular sheet divided from anterior to posterior into several named parts based on their specific attachments and the pelvic viscera they relate to:

*   **Pubococcygeus:** The thickest and most anterior main part. It is further subdivided into specialized visceral slings:
    *   *Puboprostaticus* (in males) or *Pubovaginalis* (in females): Forms a supporting sling around the prostate or vagina.
    *   *Puborectalis (Pubo-analis):* Forms a U-shaped sling around the anorectal junction, maintaining the anorectal angle, which is crucial for fecal continence.
*   **Iliococcygeus:** The posterior, thinner part of the levator ani that arises primarily from the tendinous arch of the obturator fascia and inserts into the anococcygeal ligament (forming the iliococcygeal raphe) and the coccyx. 

---

### Openings in the Pelvic Diaphragm
Because the pelvic diaphragm slopes centrally, it is traversed by major visceral tubes exiting the pelvis to reach the perineum:
1.  **Urethra:** Passes through the anterior portion of the muscular sling.
2.  **Vagina (in females):** Passes behind the urethra, supported laterally by the pubovaginalis fibers.
3.  **Anal Canal:** Traverses the posterior portion of the diaphragm, surrounded by the puborectalis sling.

> [!warning] Diagram Alert
> sagittal and superior views of the male and female pelvis showing the muscular slings of the levator ani and coccygeus forming the pelvic floor, demonstrating the midline hiatuses for the urethra, vagina, and anal canal

---

### Functions of the Pelvic Diaphragm
*   **Visceral Support:** It acts as a constant physical support for the heavy pelvic organs (urinary bladder, uterus, rectum).
*   **Intra-abdominal Pressure Management:** It contracts synchronously with the respiratory diaphragm and anterior abdominal wall muscles to resist sudden increases in intra-abdominal pressure (e.g., during coughing, sneezing, or heavy lifting).
*   **Sphincteric Action:** Specific fibers (like the puborectalis and pubovaginalis) maintain resting tone to ensure urinary and fecal continence. 
*   **Defecation and Micturition:** The muscle must actively and appropriately *relax* to allow the expulsion of urine and feces.
*   **Childbirth:** During parturition, the shape and elasticity of the pelvic diaphragm help direct the fetal head into the anteroposterior diameter of the pelvic outlet.

---

### Clinical Anatomy
*   **Pelvic Organ Prolapse:** The pelvic floor—particularly the pubococcygeus—is vulnerable to tearing or severe stretching during a difficult vaginal delivery. If the pubococcygeus and the perineal body are damaged, the structural support of the vagina is compromised. The vagina can sink into the vestibule, bringing the uterus and urinary bladder with it, leading to *uterine, vaginal, or rectal prolapse*.
*   **Fecal Incontinence:** Damage to the puborectalis sling disrupts the critical anorectal angle, compromising the main mechanism of rectal continence. 

---

### Mnemonic
To remember the three main parts of the pelvic diaphragm from anterior to posterior, remember you need to **PIC** a strong pelvic floor!
*   **P**ubococcygeus
*   **I**liococcygeus
*   **C**occygeus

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
