---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Muscles
up: 695
---

# External Anal Sphincter

The external anal sphincter is a crucial, voluntary, oval-shaped tube of **striated muscle** that surrounds the entire length of the [[anal canal]]. It forms the bulk of the anal sphincter complex and plays an essential role in maintaining fecal continence.

#### Morphology and Fiber Type
*   **Composition:** Composed predominantly of **type I slow-twitch muscle fibers**. This adaptation allows for prolonged, sustained contractions necessary for maintaining continuous resting tone and preventing involuntary defecation.
*   **Structure:** It lies external to the internal anal sphincter, separated from it by the **conjoint longitudinal coat** (a fibroelastic layer derived from the longitudinal muscle of the rectum and puborectalis). 

#### Anatomical Parts and Attachments
While historically divided into three distinct parts (deep, superficial, and subcutaneous), modern anatomical understanding treats it as a **single functional and anatomic entity**. However, describing its regions is still clinically and spatially useful:

1.  **Subcutaneous Portion (Distal):**
    *   Encircles the anal verge and lies *below* the level of the internal anal sphincter.
    *   Separated from the lowest anal epithelium by the submucosa.
    *   Its attachments to the overlying skin create the characteristic **radial skin creases** surrounding the anus.
2.  **Superficial Portion (Middle):**
    *   Surrounds the distal segment of the internal anal sphincter.
    *   **Anterior Attachment:** Decussates and inserts into the [[perineal body]].
    *   **Posterior Attachment:** Anchors to the tip of the coccyx via the **anococcygeal ligament** (raphe).
3.  **Deep Portion (Proximal/Superior):**
    *   Surrounds the upper part of the internal anal sphincter.
    *   Has no bony attachments; its uppermost fibers blend seamlessly with the fibers of the puborectalis muscle (part of the levator ani).

> [!warning] Diagram Alert
> coronal section of the anal canal showing the internal and external anal sphincters, conjoint longitudinal coat, and puborectalis muscle

#### The Anorectal Ring
The **anorectal ring** is a functionally vital muscular ring present at the anorectal junction. It is formed by the fusion of the:
*   Deep part of the external anal sphincter.
*   Internal anal sphincter.
*   Puborectalis muscle.
*Surgical significance:* Division of this ring during procedures (like fistula repair) inevitably results in rectal incontinence.

#### Sexual Dimorphism
*   **In Females:** The external anal sphincter is generally shorter and thinner. The anterior portion is particularly thin, and the transverse perinei and bulbospongiosus muscles fuse directly with the external anal sphincter in the lower perineum. Puborectalis is more clearly separated from the external sphincter anteriorly.
*   **In Males:** The muscle is thicker, and its thickness negatively correlates with advancing age. 

#### Neurovascular Supply

| Feature | Description |
| :--- | :--- |
| **Arterial Supply** | **Inferior rectal artery** (a branch of the internal pudendal artery). |
| **Venous Drainage** | Inferior rectal veins (draining into the internal pudendal vein, a part of the systemic venous system). |
| **Nerve Supply** | 1. **Inferior rectal nerve** (a branch of the [[pudendal nerve]], S2-S4). <br> 2. **Perineal branch of the 4th sacral nerve (S4)**. |

*Mnemonic for Nerve Supply of the External Anal Sphincter:* 
**"PIE"**
**P**udendal nerve (Inferior rectal branch) and 
**I**nferior sacral nerve (S4) supply the 
**E**xternal sphincter.

#### Functions and Actions
*   **Voluntary Sphincteric Action:** Under conscious control, it actively contracts to occlude the anal canal when rectal pressure rises (e.g., during increased intra-abdominal pressure from coughing or lifting).
*   **Resting Tone:** The type I slow-twitch fibers maintain a constant resting tone that keeps the anal canal closed, preventing the leakage of flatus and fluid.
*   **Defecation:** Voluntarily relaxes to allow the widening of the anal canal and the passage of feces.

#### Clinical Anatomy
*   **Perineal Tears and Episiotomy:** Because the superficial fibers attach anteriorly to the perineal body, the external anal sphincter is highly vulnerable to injury during vaginal childbirth. A severe perineal tear (third or fourth degree) or a midline episiotomy extending too far posteriorly can disrupt the sphincter, leading to fecal incontinence. 
*   **Ischio-anal Abscess and Fistula:** The loose adipose tissue of the ischio-anal fossae surrounds the external sphincter laterally and posteriorly. Infections from anal glands (located in the intersphincteric space) can track outward through the external anal sphincter, forming high or low trans-sphincteric fistulae.
*   **Fecal Incontinence:** Can be structural (direct disruption of the sphincter musculature from trauma or surgery) or neuropathic (injury to the pudendal nerve from prolonged labor or chronic straining).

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
