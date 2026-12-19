---
status: pending
tags: []
subject: Anatomy
topic: Eye
up: 1201
---
# Ligament of Lockwood

### Suspensory Ligament of Lockwood

**Definition and Eponym**
The **suspensory ligament of Lockwood** (also known simply as the *suspensory ligament of the eye*) is a distinct, thickened band of fascia located in the lower part of Tenon's capsule (the fascial sheath of the eyeball). It is named after Charles Barrett Lockwood (1856–1914), a British surgeon and anatomist.

**Shape and Position**
*   **Structure:** It is expanded in the center and narrow at its medial and lateral extremities.
*   **Position:** It is slung like a *hammock* directly below the eyeball, providing a structural bed for the globe to rest upon.

**Formation and Attachments**
The ligament is not an isolated structure; rather, it is a dense amalgamation of the fascial sheaths surrounding the extraocular muscles and ligaments of the lower orbit. It is formed by the union of:
1.  The margins of the fascial sheath of the inferior rectus muscle.
2.  The margins of the fascial sheath of the inferior oblique muscle.
3.  The medial and lateral check ligaments (which anchor it to the orbital walls).

**Functional Significance**
*   **Support:** It acts as a supportive sling (hammock) that holds up the eyeball.
*   **Stability:** By fusing with the check ligaments, it ensures the eyeball maintains its proper vertical position within the bony orbit, preventing it from resting heavily on the orbital floor.

---

#### Summary of Lockwood's Ligament Anatomy

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin / Nature** | Thickened lower portion of the fascial sheath of the eyeball (Tenon's capsule) |
| **Shape** | Hammock-like (expanded centrally, narrow at both extremities) |
| **Muscle Sheath Contributions** | Fascial sheaths of the inferior rectus and inferior oblique muscles |
| **Fascial Anchor Points** | Merges with the medial and lateral check ligaments |
| **Primary Function** | Suspends and supports the eyeball within the orbit |

---

#### Mnemonic
To easily remember the components that fuse to form the ligament of Lockwood, remember:
**"Lock the Hammock with Two Inferiors and Checks"**
*   **Lock / Hammock**: **Lock**wood's ligament acts as a **Hammock**
*   **Two Inferiors**: Sheaths of the **Inferior** rectus and **Inferior** oblique muscles
*   **Checks**: Medial and lateral **check** ligaments 

> [!warning] Diagram Alert
> A sagittal or coronal view of the orbit showing the eyeball suspended by the hammock-like suspensory ligament of Lockwood, highlighting its fusion with the fascial sheaths of the inferior rectus and inferior oblique muscles, as well as its extensions to the check ligaments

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
