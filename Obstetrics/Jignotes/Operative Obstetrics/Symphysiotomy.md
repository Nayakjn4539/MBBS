---
status: pending
tags: []
subject: Obstetrics
topic: Operative Obstetrics
up: 279
---

# Symphysiotomy

**Definition and Overview**
Symphysiotomy is an operative obstetrical procedure designed to increase the capacity of the maternal pelvis during childbirth. The operation consists of dividing the symphysis pubis strictly in the midline from above downwards until the arcuate ligament is completely severed. 

**Indications**
While largely replaced by [[cesarean section]] in modern obstetrics, it is still referenced as a management option in specific dire obstetrical emergencies:
*   Severe [[shoulder dystocia]] that is unresponsive to standard conservative maneuvers (e.g., McRoberts maneuver, Woods corkscrew maneuver).
*   Select cases of [[obstructed labor]] where alternative safe operative deliveries are unavailable.

**Procedural Steps**
The procedure must be performed with caution to protect adjacent maternal structures, particularly the [[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract|urinary tract]].

1.  **Preparation**: The patient is positioned, and adequate anesthesia/analgesia is ensured.
2.  **Protection of the Urethra**: The operator inserts the fingers of the left hand into the [[vagina]]. These intravaginal fingers are used to physically displace the [[urethra]] to one side, protecting it from the scalpel.
3.  **Incision**: A midline incision is made from above downwards through the symphysis pubis.
4.  **Division of Ligaments**: The incision is deepened until the arcuate ligament (the inferior pubic ligament) is entirely cut, allowing the pubic bones to separate slightly and increase pelvic diameter.

> [!warning] Diagram Alert
> illustration showing the midline incision of the symphysis pubis from above downwards, while the index and middle fingers of the operator's left hand inside the vagina displace the urethra laterally to prevent injury

**Delivery of the Fetus**
Following the division of the symphysis pubis, the pelvic outlet is widened. The delivery of the baby is then expedited through one of the following methods:
*   **Spontaneous Expulsion**: Aided by a liberal [[episiotomy]] to minimize soft tissue resistance.
*   **Assisted Vaginal Delivery**: If traction is required, the use of a ventouse (vacuum extractor) is the *preferred* method. Alternatively, obstetric forceps can be applied.

**Complications**
Because the procedure destabilizes the anterior pelvic ring and involves sharp dissection near the bladder and urethra, it carries significant maternal risks.

| Category | Specific Complications |
| :--- | :--- |
| **Musculoskeletal** | • Retropubic pain <br> • Osteitis pubis (inflammation of the pubic symphysis and surrounding muscle insertions) |
| **Urogynecological** | • Stress urinary incontinence <br> • Vesicovaginal fistula (a rare but severe complication where an abnormal tract forms between the bladder and the vagina) |

**Mnemonic to Remember Complications:**
Think of the acronym **ROVS** to recall the risks associated with Symphysiotomy:
*   **R**etropubic pain
*   **O**steitis pubis
*   **V**esicovaginal fistula (rare)
*   **S**tress urinary incontinence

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
