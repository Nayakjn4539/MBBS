---
status: pending
tags: []
subject: Anatomy
topic: Head And Face
up: 1079
---
# Corrugator Supercilii

> [!warning] Diagram Alert
> Anterior view of the face showing the deep dissection of the medial eyebrow to highlight the corrugator supercilii muscle

**Overview**
The corrugator supercilii is a small, pyramidal-shaped muscle of facial expression belonging to the eyelid and orbital opening group. It is located at the medial end of each eyebrow, lying deep to the frontal part of the occipitofrontalis and the orbicularis oculi, with which it is partially blended.

**Attachments**
*   **Origin:** It arises from the bone at the medial end of the superciliary arch.
*   **Insertion:** The muscle fibres pass laterally and slightly upwards to insert into the skin of the mid-eyebrow, exerting traction on the skin above the middle of the supraorbital margin.

**Neurovascular Supply**

| Structure | Description |
| :--- | :--- |
| **Nerve Supply** | Innervated by the temporal branches of the [[facial nerve]]. |
| **Blood Supply** | Supplied by branches from adjacent arteries, mainly the superficial temporal artery and the ophthalmic artery. |

**Actions and Functions**
*   **Primary Movement:** Cooperates with the orbicularis oculi to draw the eyebrows medially and downwards. 
*   **Facial Expression:** It is the principal muscle used in frowning and serves to express the emotion of dislike.
*   **Protective Role:** The downward and medial pull on the eyebrows helps to shield the eyes from bright sunlight.
*   **Surface Effect:** The combined action of these movements produces the characteristic vertical wrinkles on the supranasal strip of the forehead (between the eyebrows).

**Mnemonic**
To remember its primary role: **C**orrugator **S**upercilii **C**reates **S**orrow (responsible for frowning, signs of dislike, and vertical forehead wrinkles).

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
