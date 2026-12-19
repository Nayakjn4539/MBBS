---
status: pending
tags: []
subject: Anatomy
topic: Perineal Ligaments
up: 757
---

# Uterosacral Ligament

**Overview and Classification**
The uterosacral ligaments are vital, bilateral fibromuscular bands that act as primary mechanical supports for the uterus. They are formed by condensations of the visceral or endopelvic fascia. Together with the cardinal ligaments and pubocervical ligaments, they radiate like the spokes of a wheel around the hub of the Cervix, providing it with considerable support. 

**Anatomical Course and Attachments**
*   **Anterior Attachment:** The ligaments originate from the posterolateral aspects of the cervix and the body of the uterus.
*   **Posterior Attachment:** They connect the cervix to the periosteum of the anterior aspect of the [[Sacrum]], specifically attaching at the vertebral levels of S2 and S3.
*   **Course:** From their anterior attachment, these ligaments pass backwards on both sides of the [[Rectum]].
*   **Peritoneal Covering:** As they course posteriorly toward the sacrum, they are enclosed within the rectouterine folds of the peritoneum.

**Composition**
Unlike simple inelastic bands, the uterosacral ligaments are dynamic structures. They are composed of a distinct mixture of dense fibrous connective tissue and smooth muscle fibers.

### Summary of Anatomical Features

| Feature | Anatomical Description |
| :--- | :--- |
| **Classification** | True fibromuscular/mechanical support of the uterus |
| **Anterior Attachment** | Cervix and body of the uterus |
| **Posterior Attachment** | Anterior aspect of sacrum (S2, S3) |
| **Relations** | Passes backwards on either side of the rectum |
| **Composition** | Fibrous tissue and smooth muscle |

**Clinical Anatomy and Palpation**
*   **Rectal Examination:** Because of their posterior course, the ligaments can be palpated laterally during a digital rectal examination.
*   **Vaginal Examination:** They can be felt as thick bands of tissue passing downwards on both sides of the posterior vaginal fornix during a standard vaginal examination.
*   **Pathology:** The visceral ligaments of the pelvis play a major role in retaining organs in place; therefore, weakness or stretching of these ligaments significantly contributes to Pelvic organ prolapse. 

**Mnemonic for True Ligaments of the Uterus**
To easily remember the primary mechanical supports (true ligaments) of the uterus, use the mnemonic:
*Uterus Takes Proper Rest*
*   **U** - **U**terosacral ligaments
*   **T** - **T**ransverse cervical (Mackenrodt's / Cardinal) ligaments
*   **P** - **P**ubocervical ligaments
*   **R** - **R**ound ligaments of the uterus

> [!warning] Diagram Alert
> superior view of the female pelvic cavity showing the cervix in the center with the uterosacral ligaments passing posteriorly on either side of the rectum to attach to the sacrum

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
