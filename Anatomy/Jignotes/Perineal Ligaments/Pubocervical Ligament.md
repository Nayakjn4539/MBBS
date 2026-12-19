---
status: pending
tags: []
subject: Anatomy
topic: Perineal Ligaments
up: 758
---

# Pubocervical Ligament

The pubocervical ligaments are bilateral fibromuscular bands of connective tissue in the female pelvis. They play a critical role in the complex suspension network of the pelvic organs. 

#### Origin and Tissue Composition
*   **Derivation:** They are specialized, dense condensations of the endopelvic fascia.
*   **Composition:** Composed of a mixture of robust collagenous fibrous connective tissue and smooth muscle fibers. 

#### Attachments and Course
*   **Posterior Attachment:** The fibers originate from the anterior aspect of the cervix and the upper portion of the vagina.
*   **Course:** From their cervical and vaginal attachments, the fibers pass anteriorly (forwards). As they travel towards the anterior pelvic wall, the ligaments diverge to pass around either side of the urethra.
*   **Anterior Attachment:** They firmly anchor into the posterior surface of the pubic bones (pubic symphysis).

> [!warning] Diagram Alert
> Superior view of the female pelvic floor displaying the radiating condensations of endopelvic fascia around the cervix, including the pubocervical, transverse cervical (cardinal), and uterosacral ligaments

#### Function and Clinical Importance
The pubocervical ligaments are a major component of the mechanical/fibromuscular supports of the female reproductive tract. 
*   **Uterine Support:** They act as a stabilizing "sling" to hold the [[uterus]] in its normal anatomical position, working in conjunction with the uterosacral and transverse cervical (Mackenrodt's) ligaments to brace the cervix within the pelvic cavity.
*   **Vaginal and Urethral Support:** By tethering the upper vagina and anterior cervix to the pubis, they prevent the downward sagging (prolapse) of the pelvic organs through the urogenital hiatus during increases in intra-abdominal pressure. 

#### Homologue in Males
*   In male pelvic anatomy, the direct anatomical counterparts to the pubocervical ligaments are the medial and lateral puboprostatic ligaments, which connect the prostate gland to the posterior aspect of the pubis.

#### Mnemonic for Attachments and Course
**C-P-U** (Like a computer's central processing unit):
*   **C**ervix (Posterior attachment)
*   **P**ubis (Anterior attachment)
*   **U**rethra (The structure it diverges around)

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
