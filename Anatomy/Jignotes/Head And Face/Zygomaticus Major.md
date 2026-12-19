---
status: pending
tags: []
subject: Anatomy
topic: Head And Face
up: 1084
---
# Zygomaticus Major

The **zygomaticus major** is a paired, superficial subcutaneous muscle of the human face. It belongs to the broad category of the **muscles of facial expression** and is specifically grouped with the muscles situated around the lips and mouth opening. 

#### Anatomical Profile

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Arises from the lateral surface of the [[zygomatic bone]], positioned just lateral to the origin of the zygomaticus minor muscle. |
| **Insertion** | Fibers course diagonally downwards and medially to insert into the skin and mucosa at the angle of the mouth. |
| **Nerve Supply** | Zygomatic and buccal branches of the [[facial nerve]] (Cranial Nerve VII). |
| **Action** | Draws the angle of the mouth *upward* and *laterally*; it is the primary muscle responsible for **smiling and laughing**. |

#### Key Anatomical Relations
*   **The Modiolus**: The zygomaticus major is a critical contributor to the modiolus—a compact, mobile, fibromuscular chiasm situated roughly 1.25 cm lateral to the angle of the mouth. At this hub, its fibers interlace intimately with four other muscles: the *buccinator*, *levator anguli oris*, *risorius*, and *depressor anguli oris*.
*   **Position**: It lies superficially, crossing over the masseter and buccinator muscles as it descends from the cheekbone to the corner of the mouth. 

#### Clinical Anatomy
*   **Facial Nerve Testing**: The clinical integrity of the facial nerve and the zygomaticus major is tested by asking the patient to **"smile broadly"** or **"show your teeth"**. 
*   **Lower Motor Neuron Lesions**: In conditions such as Bell's palsy (infranuclear lesion of the facial nerve), the zygomaticus major is paralyzed on the ipsilateral side. Clinically, this presents as an inability to smile on the affected side, causing the angle of the mouth to droop and resulting in an asymmetrical facial expression.

> [!warning] Diagram Alert
> Anterior view of the face highlighting the origin and insertion of the zygomaticus major, its relation to the zygomatic bone, and its convergence at the modiolus

#### Mnemonic
To remember the branches of the facial nerve that innervate the facial muscles (including the zygomaticus major via the Zygomatic branch):
*   **T**en **Z**ebras **B**it **M**y **C**at
    *   **T**emporal
    *   **Z**ygomatic *(supplies Zygomaticus major)*
    *   **B**uccal
    *   **M**arginal mandibular
    *   **C**ervical

*(Alternatively, to easily recall its action: "The Zygomaticus Major makes a **Major Smile**.")*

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
