---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 365
---

# Serratus Anterior

The Serratus Anterior is a broad, flattened sheet of muscle situated on the lateral aspect of the chest wall. It is commonly referred to as the **boxer's muscle** or **swimmer's muscle** because of its crucial role in forward punching and swimming strokes. 

#### Attachments and Nerve Supply

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises by eight fleshy digitations from the outer surfaces of the upper 8 [[ribs]] in the midaxillary plane and from the fascia covering the intervening intercostal muscles. <br>• *1st digitation:* Arises from the outer border of the 1st rib and a rough impression on the 2nd rib.<br>• *5th–8th digitations:* Interdigitate with the costal origin of the external oblique muscle of abdomen. |
| **Insertion** | Inserts into the costal surface of scapula along its medial border. |
| **Nerve Supply** | Innervated by the Long thoracic nerve (also known as the Nerve of Bell) with root values C5, C6, C7.<br>• **C5 root:** Supplies 1st and 2nd digitations.<br>• **C6 root:** Supplies 3rd and 4th digitations.<br>• **C7 root:** Supplies 5th to 8th digitations. |

#### Actions
*   **Protraction:** Along with the [[Pectoralis minor]], it draws the [[scapula]] forward around the chest wall, an action essential for pushing and punching.
*   **Overhead Abduction:** Works synergistically with the Trapezius muscle to rotate the scapula upwards, which allows for 90°–180° of overhead abduction at the [[shoulder joint]].

#### Anatomical Relations
*   It forms the upper part of the medial wall of axilla along with the upper four ribs and their corresponding intercostal muscles.

#### Clinical Anatomy
*   **Winging of scapula**: Paralysis of the Serratus Anterior due to injury to the Long thoracic nerve causes the medial border of scapula to lift off the thoracic wall and become unduly prominent. 
*   **Loss of Abduction**: A patient with this paralysis is unable to perform overhead abduction of the arm beyond 90°.
*   **Boxer's palsy / Swimmer's palsy**: Because the muscle is paralyzed, the patient loses the ability to perform forceful forward pushing, hitting an opponent, or making effective swimming strokes.
*   **Clinical Testing**: The integrity of the Serratus Anterior is tested by asking the patient to push against a wall with outstretched hands; in a paralyzed state, the winging of scapula immediately becomes obvious during this pushing attempt.

> **Mnemonic for Nerve Supply & Action:**
> *“**C5, C6, C7** raise your arms to **heaven**!”* 
> (The long thoracic nerve roots C5, C6, C7 supply the muscle responsible for raising the arm above 90°).

> [!warning] Diagram Alert
> A lateral view of the thoracic wall demonstrating the eight digitations of the serratus anterior muscle originating from the ribs and inserting into the medial border of the scapula, along with a clinical sketch of winging of the scapula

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
