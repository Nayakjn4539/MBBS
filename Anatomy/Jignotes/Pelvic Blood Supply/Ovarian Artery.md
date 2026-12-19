---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Blood Supply
up: 710
---

# Ovarian Artery

The ovarian artery is the major arterial supply to the female gonads and serves as a vital component of the pelvic blood circulation. It is the female homologue of the testicular artery.

#### Origin
*   **Source:** Arises from the anterior/lateral aspect of the [[abdominal aorta]].
*   **Level:** Originates just below the origin of the renal arteries, at the level of the **L2 vertebra**.

#### Anatomical Course and Relations
*   **Abdominal Course:** It descends obliquely over the posterior abdominal wall, lying strictly retroperitoneally (behind the peritoneum). 
*   **Entering the Pelvis:** At the *linea terminalis* (pelvic brim), it crosses anterior to the external iliac artery and vein to enter the lesser pelvis.
*   **Ligamentous Course:** It turns medially and enters the suspensory ligament of the ovary (infundibulopelvic ligament) to reach the adnexa.
*   **Termination:** After reaching the ovary, it continues medially between the two layers of the broad ligament of the uterus, running just below the uterine tube.

#### Branches and Distribution
The ovarian artery provides blood to multiple structures along its descent and within the pelvis:
1.  **Ovarian Branches:** Enter the hilum of the ovary via the *mesovarium* to supply the ovarian parenchyma.
2.  **Tubal Branches:** Run within the *mesosalpinx* to supply the lateral aspect (infundibulum and ampulla) of the uterine (Fallopian) tube.
3.  **Ureteric Branches:** Provide small twigs to supply the pelvic portion of the ureter.
4.  **Round Ligament Branches:** Small branches accompany the round ligament of the uterus through the inguinal canal, ultimately supplying the skin of the labium majus and the inguinal region.

#### Anastomoses
*   Within the broad ligament, near the hilum of the ovary, the ovarian artery forms a robust and functionally critical anastomosis with the ovarian branches of the uterine artery. 
*   This rich collateral network ensures that if one arterial source is compromised (e.g., surgical ligation), the ovaries and tubes remain viable.

#### Venous Drainage
*   The ovarian artery is intimately surrounded by the **pampiniform plexus** of veins within the suspensory ligament.
*   These veins eventually coalesce to form a single ovarian vein. The right ovarian vein drains directly into the inferior vena cava, while the left ovarian vein drains into the left renal vein.

#### Embryological Basis of its Course
*   Early in intrauterine life, the ovaries develop high up on the posterior abdominal wall, flanking the vertebral column just inferior to the kidneys. 
*   Consequently, the initial arterial branches from the aorta are very short. As the ovaries descend into the true pelvis during fetal development, they drag their blood supply with them, causing the ovarian arteries to significantly lengthen into their long, characteristic descent.

#### Clinical and Surgical Anatomy
*   **Oophorectomy (Removal of the Ovary):** During surgical removal of the ovary, the suspensory ligament of the ovary is ligated to secure the ovarian vessels. Surgeons must be extremely careful to identify and protect the underlying ureter, which runs in close proximity to the ovarian vessels at the pelvic brim.
*   **Ureteric Blood Supply:** Because the ovarian artery supplies the ureter, stripping the ureter excessively of its adventitia during pelvic surgery can lead to ureteric ischemia and necrosis.

> [!warning] Diagram Alert
> Course of the ovarian artery from the abdominal aorta, descending across the pelvic brim, traversing the suspensory ligament, and forming an anastomosis with the uterine artery within the broad ligament

#### Mnemonics
*   **Origin Level:** **O**varies **A**re **A**t **L2** -> **O**varian **A**rtery from **A**orta at **L2**.
*   **Branches:** **OUT** -> **O**varian, **U**reteric, **T**ubal branches.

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
