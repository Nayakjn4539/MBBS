---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 572
---

# Conjoint Tendon

### Conjoint Tendon (Conjoined Aponeurosis)

**Definition and Formation**
The conjoint tendon is a significant fibromuscular structure located in the lower anterior abdominal wall. 
*   **Muscular Origin:** It is formed by the distal union of the lowest aponeurotic fibres of the internal oblique muscle and the transversus abdominis muscle. 
*   **Anatomical Nomenclature:** While classically taught as the "conjoint tendon," this conventional description has been challenged. Many anatomists propose the alternative term *conjoined aponeurosis*, as it more accurately describes the structural union of these muscles. A true, localized, thick tendinous structure forming a "conjoint tendon" actually occurs quite rarely. 
*   During anatomical dissection, the distinct arching fibres of the internal oblique can be traced directly as they merge into the conjoint tendon.

**Anatomical Position and Relations**
The conjoint tendon plays a crucial role in the architecture of the groin:
*   **Inguinal Canal:** It forms the medial reinforcement of the posterior wall of the [[inguinal canal]]. 
*   **Location:** It is situated immediately posterior to the superficial (external) inguinal ring.
*   **Attachments:** It descends to attach to the pubic crest and the pectineal line of the pubis, anchoring the lower abdominal musculature firmly to the pelvis.

**Clinical Anatomy**
The structural integrity of the conjoint tendon is vital for preventing the protrusion of abdominal contents.
*   **Direct Inguinal Hernia:** The primary anatomical basis for a direct inguinal hernia is the weakness of the conjoint tendon. 
*   **Mechanism of Herniation:** When the conjoint tendon weakens, a peritoneal sac can protrude anteriorly directly through the posterior wall of the inguinal canal. 
*   **Landmarks:** This direct herniation emerges immediately behind the superficial inguinal ring and is always located *medial* to the inferior epigastric vessels.

> [!warning] Diagram Alert
> A cross-sectional or anterior view of the inguinal canal showing the arching fibres of the internal oblique and transversus abdominis merging to form the conjoint tendon, highlighting its position behind the superficial inguinal ring and medial to the inferior epigastric vessels.

**Mnemonic**
To remember the muscles that fuse to form the Conjoint Tendon, remember: 
**IOTA**
*   **I**nternal **O**blique
*   **T**ransversus **A**bdominis
*(An **IOTA** of weakness here causes a direct hernia!)*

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
