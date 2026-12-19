---
status: Done
tags: []
subject: Obstetrics
topic: Anatomy Of Female Reproductive Organs
up: 3
---

# Pelvic floor

### Anatomy of the Pelvic Floor
The pelvic floor is a vital fibromuscular partition that supports the pelvic organs in the upright position and maintains the closure of the pelvic outlet. It plays a critical role in the complex interaction between the pelvic muscles and the [[Pelvic Cellular tissue#Endopelvic Fascia|endopelvic fascia]] to keep structures like the [[uterus]], [[vagina]], and rectum perfectly in place.

#### Components of the Pelvic Floor
The complete structure of the floor is formed by several important muscles and their investing fascia. 
*   **Levator ani muscle** (Major component)
*   **Coccygeus muscle** (Also called ischiococcygeus)
*   **External anal sphincter**
*   **Urethral sphincter**
*   **Deep perineal muscles**

> [!warning] Diagram Alert
> schematic representation of the pelvic floor muscles from a superior view showing the levator ani coccygeus and urogenital hiatus
![Pelvic Floor](https://ars.els-cdn.com/content/image/1-s2.0-S0039610908000042-gr5.jpg)

---

### **The Pelvic Diaphragm**
The pelvic diaphragm is a funnel-shaped support that covers the space from the pubic bone anteriorly to the coccyx posteriorly, stretching from one pelvic side wall to another. It is primarily composed of the levator ani muscle covered by [[pelvic fascia]]. 

**Mnemonic to remember the main muscles of the Pelvic Diaphragm:**
*   **P**elvic **P**ressure **I**s **C**ontrolled:
    *   **P**uborectalis
    *   **P**ubococcygeus
    *   **I**liococcygeus
    *   **C**occygeus

#### 1. The Levator Ani Muscle
![Levator Ani|757](https://kirurgen.dk/__l5e/assets-v1/70373c27-c0b0-4543-a7fd-21486c81a4d4/AdobeStock_671913380-1024x695.jpeg)
This extensive muscle mass acts as a hammock for the pelvic viscera. 
*   **Origin:** The muscle fibers arise from the arcus tendineus (also known as the white line), which is a thickening of the fascial covering of the obturator internus muscle, extending from the pubic bone to the ischial spine.
*   **Components:**
    *   **Puborectalis**: Medial and anterior fibers that originate from the pubis and form a sling around the anorectal junction. Some fibers cross the lateral vaginal wall and insert into the vagina and perineal body, specifically referred to as the **pubovaginalis**.
    *   **Pubococcygeus**: The main intermediate portion.
    *   **Iliococcygeus**: The lateral and most posterior component of the levator ani.
*   **Insertion:** The fibers pass backwards and medially to insert into the perineal body, rectal wall, anococcygeal raphe, and coccyx.
*   **Action:** 
    *   Provides constant resting tone to keep the pelvic floor closed, preventing herniation.
    *   Forms a sling around the [[urethra]], vagina, and rectum, pulling them anteriorly toward the pubis.
    *   Upon active contraction, it causes these visceral structures to become kinked and narrowed. 

#### 2. The Coccygeus Muscle
*   **Origin:** Extends from the ischial spine.
*   **Insertion:** Attaches to the coccyx.
*   *Note:* It is not structurally a part of the levator ani, but completes the posterior aspect of the pelvic diaphragm.

---
### Gaps in the Pelvic Floor
The pelvic floor is not a completely solid sheet; it features two midline physiological gaps to allow the passage of the urinary, genital, and gastrointestinal tracts.

| Gap Name | Description | Structures Transmitted |
| :--- | :--- | :--- |
| **Hiatus urogenitalis** | Anterior midline gap bridged by muscles and fascia of the urogenital triangle. | Pierced by the **urethra** and **vagina**. |
| **Hiatus rectalis** | Posterior midline gap. | Transmits the **rectum**. |

---

### Structures in Relation to the Pelvic Floor
The superior surface of the pelvic floor serves as a bed for numerous vital structures within the true pelvis. 

#### Superior Relations
*   **Pelvic organs**: Arranged from anterior to posterior in the following sequence:
    1.  [[Urinary bladder]]
    2.  Vagina
    3.  Uterus
    4.  Rectum
*   **[[Pelvic cellular tissue]]**: Fills all the available empty spaces between the pelvic peritoneum and the upper surface of the levator ani.
*   **[[Ureter]]**: The pelvic ureter lies directly on the floor in relation to the lateral vaginal fornix. It sits below the uterine artery and above the vaginal artery.
*   **Pelvic nerves**: Lie on the superior surface to provide innervation to the regional structures.

---

### Clinical Significance
*   **Support & Prolapse:** The combined continuous resting tone of the levator ani and the intact ligaments (like cardinal ligaments and uterosacral ligaments) prevent pelvic organ prolapse. The uterus and upper vagina naturally lie horizontally over the pelvic floor, preventing them from sliding down. 
*   **Childbirth Trauma:** Overstretching, avulsion, or denervation of the pelvic diaphragm components during vaginal delivery can compromise the integrity of the hiatus urogenitalis, leading to subsequent vaginal wall prolapse or [[urinary incontinence]].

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
