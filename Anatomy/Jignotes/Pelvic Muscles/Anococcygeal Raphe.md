---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Muscles
up: 697
---

# Anococcygeal Raphe

### Anococcygeal Raphe (Anococcygeal Ligament)

The **anococcygeal raphe** (frequently referred to interchangeably with the anococcygeal ligament or anococcygeal body) is a firm, midline connective tissue band and tendinous seam located in the posterior aspect of the perineum and pelvic floor. It serves as a crucial anchoring point for the musculature of the pelvic diaphragm and the anal sphincters.

> [!warning] Diagram Alert
> Midline sagittal section of the pelvis showing the attachment of the anococcygeal raphe extending from the posterior wall of the anal canal to the tip of the coccyx

#### Formation and Composition
The anococcygeal raphe is formed by the decussation (interlocking) of muscle fibers and fascial condensations from both sides of the pelvic floor. It is classically described as having complex structural layers containing both smooth and skeletal muscle fibers. 
*   **Superficial components:** Formed by the posterior attachment fibers of the [[External anal sphincter]].
*   **Deep components:** Formed by the union of the right and left [[Levator ani]] muscles (specifically the *iliococcygeus* and *pubococcygeus* parts) which meet in the midline posterior to the anorectal junction.

*Recent anatomical hypotheses suggest that the classically described anococcygeal raphe is simply the superficial expression of the broader anococcygeal ligament complex*.

#### Anatomical Attachments
| Direction | Attachment Point |
| :--- | :--- |
| **Anteriorly** | Posterior wall of the [[Anal canal]] and the external anal sphincter. |
| **Posteriorly** | The tip and lateral borders of the [[Coccyx]]. |
| **Laterally** | Blends with the muscle bellies of the levator ani. |

#### Anatomical Relations
Understanding the spatial relations of the anococcygeal raphe is highly important for perineal and pelvic surgeries:
*   **Superiorly:** The lower rectum and the presacral fascia.
*   **Inferiorly:** Covered by the skin and subcutaneous fat of the intergluteal cleft (natal cleft).
*   **Laterally:** The fat-filled ischioanal fossae. The anococcygeal raphe acts as a partial midline barrier between the right and left ischioanal fossae.

#### Functions
1.  **Anchor Point:** Provides a stable posterior midline anchor for the external anal sphincter and the levator ani muscles.
2.  **Pelvic Support:** Acts as a supportive sling for the posterior pelvic viscera, particularly maintaining the position of the rectum and holding the anorectal flexure in place.
3.  **Defecation Mechanics:** Provides mechanical leverage for the levator ani and anal sphincters to contract effectively during the maintenance of fecal continence and the controlled expulsion of feces.

#### Clinical Anatomy
*   **Spread of Infection (Horseshoe Abscess):** The ischioanal fossae on the right and left sides communicate with each other deep to the skin but superficial to the anococcygeal raphe. An abscess in one ischioanal fossa can track across the midline through this potential space (the deep postanal space) to the opposite side, forming a characteristic "horseshoe" abscess.
*   **Proctology and Rectal Surgery:** During an abdominoperineal resection (excision of the rectum and anal canal for rectal carcinoma), the surgeon must divide the levator ani and the anococcygeal raphe to mobilize and completely remove the anorectal segment.
*   **Obstetrics:** While the *perineal body* (anterior to the anus) is the primary structure at risk for tearing during childbirth, severe posterior perineal tears or aggressive episiotomies can occasionally extend backward toward the anal canal and disrupt the structures anchoring into the anococcygeal raphe. 

***

**Mnemonic:** 
To remember the attachments of the **ARC** (Anococcygeal Raphe):
**A**nus to
**R**aphe to
**C**occyx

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
