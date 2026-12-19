---
status: pending
tags: []
subject: Obstetrics
topic: Anaotmy Of Female Reproductive Organs
up: 10
---
# Pelvic Fascia
### Pelvic Fascia and Pelvic Cellular Tissue
**Definition and Anatomical Location**
The pelvic fascia and [[pelvic cellular tissue]] consist of a layer of connective tissue that lies between the pelvic peritoneum above and the [[pelvic floor]] (specifically the superior surface of the levator ani muscle) below. It functions to fill up all the available empty spaces within the pelvic cavity and covers the muscles forming the pelvic diaphragm. 

**Histological Composition**
This tissue framework is predominantly composed of:
*   Fatty tissues
*   Connective tissues
*   Unstriated muscle fibers (smooth muscle)

---

### Key Subdivisions and Condensations

#### Parametrium
The specific distribution of the pelvic cellular tissue that surrounds the vaginal vault, the supravaginal portion of the cervix, and extends laterally into the layers of the broad ligament is referred to as the **[[Pelvic Fascia#Parametrium|parametrium]]**. 

#### Ligamentous Condensations 
While much of the [[Pelvic Cellular tissue#Endopelvic Fascia|endopelvic fascia]] consists of loose tissue, specialized condensations of this fascia occur, most notably near the cervico-vaginal junction. These thickened fascial bands extend from the pelvic viscera to the pelvic walls on either side, forming the true ligamentous supports of the [[uterus]] and [[vagina]]. 

The primary ligaments formed by these condensations include:
1.  **Mackenrodt’s ligaments**: Also known as the cardinal ligaments or transverse cervical ligaments. They extend from the lateral margins of the cervix and upper vagina to the lateral pelvic walls.
2.  **Uterosacral ligaments**: Extend from the posterior aspect of the cervix and upper vagina, passing backwards to attach to the anterior surface of the sacrum.
3.  **Vesicocervical ligaments** (or vesicocervical fascia): Extend anteriorly, connecting the cervix to the [[urinary bladder]].

*Mnemonic to remember the major fascial ligaments of the uterus:* **MUV**
*   **M** – Mackenrodt's ligaments
*   **U** – Uterosacral ligaments
*   **V** – Vesicocervical ligaments
---

### Functional and Clinical Significance
#### Pelvic Organ Support
The pelvic organs are maintained in their normal anatomical positions through a complex interaction between the muscular pelvic floor (primarily the levator ani muscle) and the endopelvic fascia. 
*   The body of the uterus itself lacks strong ligamentous support.
*   Instead, the cervix and the upper vagina are firmly held in place horizontally over the pelvic floor by the tension-free suspension provided by the cardinal ligaments and uterosacral ligaments. 
*   The resting tone of the levator ani keeps the pelvic floor closed, preventing herniation of the viscera.
#### Pathogenesis of Pelvic Organ Prolapse
Defects, stretching, or tearing of the endopelvic fascia and its ligamentous condensations (often due to the trauma of childbirth, chronic increased intra-abdominal pressure, or hypoestrogenism) compromise the support system. This weakness leads to the herniation of pelvic organs, resulting in conditions categorized under pelvic organ prolapse, such as:
*   **[[Uterine prolapse]]**
*   **Cystocele** (prolapse of the bladder into the anterior vaginal wall)
*   **Rectocele** (prolapse of the rectum into the posterior vaginal wall)
*   **Enterocele** (herniation of the pouch of Douglas)
#### Surgical Importance
A thorough understanding of the pelvic fascia and its anatomical planes is crucial during gynecological and pelvic reconstructive surgeries:
*   **[[Hysterectomy]]**: Dissection involves clamping, cutting, and ligating the fascial condensations, specifically the cardinal ligaments and uterosacral ligaments, to free the uterus. The lateral angles of the vaginal cuff are subsequently secured to these ligaments to prevent future vaginal vault prolapse.
*   **Pelvic Reconstructive Surgery**: Procedures like anterior colporrhaphy involve plicating the weakened vesicocervical fascia to correct a cystocele. Vault suspension surgeries often utilize the uterosacral ligaments or the sacrospinous ligament to restore apical support.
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
