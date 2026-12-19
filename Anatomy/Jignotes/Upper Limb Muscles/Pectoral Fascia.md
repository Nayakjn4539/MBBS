---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 366
---

# Pectoral Fascia

**Overview and Characteristics**
*   The pectoral fascia is the thin layer of [[deep fascia]] that envelops the pectoralis major muscle.
*   It is closely anchored to the muscle via numerous fibrous septa that pass deep between the muscle fasciculi.
*   It remains loosely adherent to the septum dividing the sternal and clavicular heads of the [[pectoralis major]].
*   It provides a bed for the mammary gland ([[breast]]), which lies directly upon the deep pectoral fascia covering both the pectoralis major and the serratus anterior muscle.

> [!warning] Diagram Alert
> structural boundaries and fascial continuities of the pectoral fascia covering the pectoralis major muscle

**Attachments and Continuities**
The pectoral fascia has continuous anatomical extensions across the thorax and upper limb, adapting to local structures:
*   **Superiorly (Cranially):** Blends with the [[periosteum]] of the [[clavicle]] and the anterior capsule of the [[sternoclavicular joint]].
*   **Medially (Anteriorly):** Firmly attached to the anterior surface of the [[sternum]].
*   **Inferiorly (Caudally):** Continues downwards over the [[thoracic wall]] to blend with the fascia of the [[rectus sheath]].
*   **Superolaterally:** Traverses over the infraclavicular fossa and the deltopectoral groove to become continuous with the deltoid fascia (the fascia covering the deltoid muscle). Here, it forms the roof of the infraclavicular fossa located between the muscular attachments of the pectoralis major and [[deltoid]].
*   **Inferolaterally:** Curves around the inferolateral border of the pectoralis major and the [[latissimus dorsi]]. In this region, it thickens significantly to form the axillary fascia, which constitutes the floor of the [[axilla]].

**Deep Extensions and the Axillary Fascia**
*   **Formation of the [[Clavipectoral Fascia]]:** At the caudal edge of the pectoralis major, a deep lamina of the pectoral fascia ascends to enclose the caudal border of the pectoralis minor muscle. As it extends to the upper edge of the [[pectoralis minor]], it continues as the clavipectoral fascia.
*   **Hollow of the Armpit:** The axillary fascia (its inferolateral continuation) tethers the axillary skin to the floor of the axilla, creating the characteristic hollow of the armpit. This tethering structure is sometimes clinically referred to as the suspensory ligament of the axilla.
*   **Piercing Structures:** The axillary fascia is notably pierced by the axillary tail of Spence (the lateral tail of the breast).

| Direction | Fascial Continuity / Bony Attachment |
| :--- | :--- |
| **Cranial (Superior)** | Clavicle (periosteum) and sternoclavicular joint capsule |
| **Medial** | Sternum |
| **Caudal (Inferior)** | Rectus sheath |
| **Superolateral** | Deltoid fascia (over the deltopectoral groove) |
| **Inferolateral** | Axillary fascia |

**Mnemonic for Pectoral Fascia Continuities:**
*To easily remember where the pectoral fascia extends, remember:*
**C**razy **S**urgeons **D**issect **A**natomical **R**egions
*   **C**lavicle (Superior)
*   **S**ternum (Medial)
*   **D**eltoid Fascia (Superolateral)
*   **A**xillary Fascia (Inferolateral)
*   **R**ectus Sheath (Inferior)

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
