---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 414
---

# Flexor Digiti Minimi Brevis

> [!warning] Diagram Alert
> anterior view of the palm showing the hypothenar eminence muscles including flexor digiti minimi brevis

The flexor digiti minimi brevis (often referred to simply as the flexor digiti minimi in the upper limb) is an intrinsic muscle of the hand that forms a key component of the hypothenar eminence. 

#### Anatomical Position and Relations
*   **Topography:** It is situated in the medial aspect of the palm, located just lateral to the [[abductor digiti minimi]].
*   **Deep Relations:** The [[opponens digiti minimi]] lies on a deeper plane to both the flexor digiti minimi and the abductor digiti minimi. 

#### Attachments, Nerve Supply, and Action

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the [[flexor retinaculum]]. |
| **Insertion** | Attaches to the base of the proximal phalanx of the little finger. |
| **Nerve Supply** | Innervated by the deep branch of ulnar nerve. |
| **Action** | Flexes the little finger at the metacarpophalangeal joint. |

#### Clinical Anatomy
*   **Nerve Injury:** Because the flexor digiti minimi is supplied by the [[ulnar nerve]], any injury to this nerve (such as at the elbow or within [[Guyon's canal]]) leads to paralysis of the hypothenar muscles. This contributes to a significant functional deficit and characteristic deformities like the ulnar claw hand.

#### Mnemonic
To easily remember the four hypothenar muscles located on the medial side of the palm and supplied by the ulnar nerve, use the mnemonic **"All For One Pal"**:
*   **A**ll = Abductor digiti minimi
*   **F**or = Flexor digiti minimi
*   **O**ne = Opponens digiti minimi
*   **Pal** = [[Palmaris brevis]] (a subcutaneous muscle)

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
