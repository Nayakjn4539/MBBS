---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 811
---

# Pubofemoral Ligament

The pubofemoral ligament is a strong, triangular-shaped fibrous band that reinforces the inferior and anterior aspects of the capsule of the [[Hip joint]]. It forms a crucial part of the stabilizing ligamentous complex of the hip, working in conjunction with the other major ligaments to restrict excessive movement.

#### Morphology and Location
*   **Shape:** It is distinctly triangular in shape, presenting a broad base proximally and a narrowed apex distally.
*   **Position:** It provides crucial support to the hip joint inferomedially.

#### Attachments
**1. Superior/Proximal Attachments (Base)**
The broad base of this triangular ligament attaches to several bony and membranous landmarks on the pelvis:
*   Iliopubic eminence.
*   Superior pubic ramus.
*   Obturator crest.
*   Obturator membrane.

**2. Inferior/Distal Attachments (Apex)**
As the ligament descends inferolaterally, it narrows and merges with other structures:
*   It blends directly into the anteroinferior part of the fibrous joint capsule.
*   It merges with the deep surface of the descending (lower) band of the [[Iliofemoral ligament]].

> [!warning] Diagram Alert
> anterior view of the hip joint showing the triangular pubofemoral ligament arising from the pubis and blending with the joint capsule and iliofemoral ligament

#### Structural Characteristics
*   The ligament's fibrous architecture is not entirely uniform and has been anatomically described as consisting of **multiple crura** (distinct bands or legs) as it fans out from its origin to its insertion.

#### Summary of the Pubofemoral Ligament

| Feature | Description |
| :--- | :--- |
| **Shape** | Triangular |
| **Location** | Inferomedial aspect of the hip joint |
| **Superior Attachments** | Iliopubic eminence, superior pubic ramus, obturator crest, obturator membrane |
| **Inferior Attachments** | Anteroinferior joint capsule, deep surface of the lower band of the iliofemoral ligament |
| **Structural Make-up** | Consists of multiple crura |

***

**Mnemonic to remember the superior (proximal) attachments:**
**"I S**ee **O**ur **O**bturator"
*   **I** = **I**liopubic eminence
*   **S** = **S**uperior pubic ramus
*   **O** = **O**bturator crest
*   **O** = **O**bturator membrane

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
