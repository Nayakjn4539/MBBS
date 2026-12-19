---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Muscles
up: 687
---

# Coccygeus

### Coccygeus Muscle (Ischiococcygeus)

**General Features**
* The **coccygeus** (also known as the ischiococcygeus) is a small, flat, triangular muscle located in the posterior part of the true pelvis. 
* Together with the levator ani (pubococcygeus and iliococcygeus), it forms the [[pelvic diaphragm]], which serves as a muscular sling separating the pelvic cavity above from the perineum below.
* Morphologically, it completes the pelvic floor posteriorly. 

**Attachments and Innervation**

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Arises from the pelvic surface of the ischial spine and the adjacent pelvic surface of the sacrospinous ligament. |
| **Insertion** | Inserts into the lateral margins of the [[coccyx]] and the side of the fifth sacral vertebra (S5). |
| **Nerve Supply** | Branches from the anterior rami of the fourth and fifth sacral nerves (S4, S5). |
| **Action** | Works with the levator ani to support the pelvic viscera; pulls the coccyx forward (flexion) after it has been pushed backwards during defecation or childbirth. |

**Morphological and Embryological Significance**
* **Relationship with Ligaments:** The coccygeus muscle corresponds exactly with the [[sacrospinous ligament]]. In humans, the sacrospinous ligament is a degenerated, fibrous part of the coccygeus muscle's aponeurosis. Their developmental presence is inversely proportional (a highly developed muscle corresponds to a thinner ligament, and vice versa).
* **Development:** It is derived from the ventrolateral (hypaxial) divisions of the S2–Co1 myotomes.

**Important Anatomical Relations**
* **Anterior/Pelvic Surface:** Faces the pelvic cavity and assists in supporting the posterior pelvic organs, notably the rectum.
* **Posterior/Gluteal Surface:** Blends intimately with the sacrospinous ligament.
* **Superior Border:** Lies adjacent and parallel to the inferior border of the piriformis muscle.
* **Inferior Border:** Continuous with the posterior border of the iliococcygeus portion of the levator ani muscle.

> [!warning] Diagram Alert
> Superior view of the pelvic cavity illustrating the pelvic diaphragm, highlighting the coccygeus muscle extending from the ischial spine to the lateral margins of the sacrum and coccyx

**Mnemonic**
To remember the nerve roots supplying the Coccygeus muscle (S4, S5):
* **"Coccygeus needs Four and Five, to keep the pelvic floor alive!"**

**Clinical Anatomy**
* **Pelvic Visceral Support:** Along with the levator ani, the coccygeus maintains resting tone to support the abdominopelvic viscera and actively contracts to withstand sudden increases in intra-abdominal pressure (e.g., during coughing, sneezing, or lifting).
* **Childbirth and Pelvic Floor Trauma:** During parturition, the fetal head pushes the coccyx backward. The coccygeus is responsible for pulling the coccyx back into its normal position post-delivery. Excessive stretching or tearing of the pelvic floor during childbirth can weaken the pelvic diaphragm, contributing to pelvic organ prolapse (such as uterine or rectal prolapse), though the levator ani complex is generally more susceptible to tearing than the coccygeus.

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
