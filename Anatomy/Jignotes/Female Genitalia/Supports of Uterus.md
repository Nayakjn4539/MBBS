---
status: pending
tags: []
subject: Anatomy
topic: Female Genitalia
up: 735
---
# Supports of Uterus

### Classification of Uterine Supports
The stability of the uterus within the pelvic cavity is maintained by a complex, integrated system of muscular, fascial, and ligamentous structures. These supports prevent the uterus from descending through the vaginal canal under the influence of gravity and raised intra-abdominal pressure. 

They are broadly classified into **primary supports** (which provide the actual active and mechanical support) and **secondary supports** (peritoneal reflections of doubtful supportive value).

| Category | Sub-category | Structures |
| :--- | :--- | :--- |
| **Primary Supports** | Muscular (Active) | [[Pelvic diaphragm]], [[Perineal body]], Urethral sphincter mechanism |
| | Fibromuscular/Mechanical | Uterine axis, Pubocervical ligaments, Transverse cervical ligaments, Uterosacral ligaments, Round ligaments of the uterus |
| **Secondary Supports** | Peritoneal Folds | Broad ligaments, Vesicouterine fold, Rectouterine fold |

---

### Primary Muscular (Active) Supports
The musculature of the pelvic floor forms a dynamic, supportive sling that actively maintains the pelvic organs in place and resists any sudden rise in intra-abdominal pressure.

*   **Pelvic Diaphragm:** Forms a broad muscular sheet fundamentally supporting all pelvic viscera. The *pubococcygeus* part of the levator ani muscle is particularly important. Some of its fibers form a supportive sling and a sphincter for the vagina, thereby indirectly supporting the uterus sitting above it. 
*   **Perineal Body:** A central fibromuscular node where ten muscles of the perineum converge and interlace. It acts as an essential anchor for the levator ani and the pelvic floor. If the perineal body is torn during childbirth, the anchor is lost, predisposing the patient to uterine descent.
*   **Urethral Sphincter Mechanism:** Distal urethral sphincter components also contribute to the anterior pelvic floor integrity.

---

### Primary Fibromuscular (Mechanical) Supports
These are condensations of the endopelvic fascia that radiate like the spokes of a wheel around the hub of the uterine cervix, tethering it to the walls of the pelvis.

#### 1. Uterine Axis
*   The normal orientation of the uterus is **anteverted** (forward tilting of the uterus relative to the vagina at an angle of 90°) and **anteflexed** (forward bending of the uterine body relative to the cervix at an angle of 125°).
*   *Mechanism of support:* This angulation ensures that any rise in intra-abdominal pressure pushes the body of the uterus anteriorly against the urinary bladder and pubic symphysis, rather than pushing it straight down into the vaginal canal.

#### 2. Transverse Cervical Ligaments (of Mackenrodt)
*   **Synonyms:** Cardinal ligaments, lateral cervical ligaments, paracervical ligaments.
*   **Anatomy:** These are strong, fan-shaped condensations of the endopelvic fascia located on each side of the cervix. They extend from the lateral aspects of the cervix and upper vaginal fornices to the lateral pelvic walls.
*   **Function:** They form a hammock-like structure that serves as the **main ligamentous support** of the uterus.
*   **Relations:** The uterine vessels and the lower parts of the ureters traverse these ligaments. 

#### 3. Uterosacral Ligaments
*   **Anatomy:** Prominent bands of endopelvic fascia and smooth muscle that pass backwards from the posterolateral aspect of the cervix and uterine body, travel on either side of the rectum, and attach to the periosteum of the sacrum (at S2 and S3 levels).
*   **Function:** They securely anchor the cervix backward against the sacrum, maintaining the vital angle of anteversion.
*   **Clinical Palpation:** Enclosed within the rectouterine folds, they can be felt as thick bands during a per-vaginal (PV) or per-rectal (PR) examination.

#### 4. Pubocervical Ligaments
*   **Anatomy:** Two fascial bands connecting the anterior aspect of the cervix and upper vagina to the posterior surface of the pubic bones.
*   **Function:** They pass forward around the urethra and bladder, pulling the cervix anteriorly and providing a hammock for the bladder.

#### 5. Round Ligaments of the Uterus
*   **Anatomy:** Fibromuscular bands (about 10–12 cm long) extending from the superolateral angles (cornua) of the uterus. They course through the broad ligament, enter the deep inguinal ring, traverse the inguinal canal, and emerge through the superficial inguinal ring to blend with the subcutaneous tissue of the anterior third of the labia majora.
*   **Function:** They pull the fundus of the uterus forward, acting as a dynamic tether to actively maintain the anteverted and anteflexed position.

> **Mnemonic:** To remember the primary ligamentous supports, remember **PUT R**ings on the cervix! 
> **P**ubocervical, **U**terosacral, **T**ransverse cervical (Mackenrodt's), **R**ound ligaments.

> [!warning] Diagram Alert
> superior view of the ligamentous supports of the uterus radiating like spokes of a wheel from the cervix

---

### Secondary Supports (Peritoneal)
These are reflections of the pelvic peritoneum. They are lax and distensible to accommodate filling of the bladder and rectum, providing no significant mechanical strength but helping to maintain relative compartmentalization.

*   **Broad Ligaments:** Double folds of peritoneum extending from the lateral margins of the uterus to the lateral pelvic walls. They prevent side-to-side displacement of the uterus.
*   **Vesicouterine Pouch/Fold:** The peritoneal reflection from the anterior surface of the uterus to the superior surface of the bladder.
*   **Rectouterine Pouch (of Douglas) / Fold:** The peritoneal reflection from the posterior surface of the uterus and posterior vaginal fornix onto the anterior rectum.

> [!warning] Diagram Alert
> sagittal section of the female pelvis showing the uterine axis, vesicouterine pouch, and rectouterine pouch

---

### Clinical Anatomy: Uterine Prolapse
*   **Pathogenesis:** Damage, excessive stretching, or tearing of the primary supports (especially the transverse cervical ligaments, levator ani, and perineal body) during difficult or repeated vaginal deliveries leads to a loss of pelvic floor integrity.
*   **Presentation:** Gravity and intra-abdominal pressure cause the uterus to sag downwards into the vaginal canal, a condition known as [[Uterine prolapse]] (or procidentia in severe, complete cases). It is often accompanied by the prolapse of the anterior vaginal wall/bladder (cystocele) or posterior vaginal wall/rectum (rectocele).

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
