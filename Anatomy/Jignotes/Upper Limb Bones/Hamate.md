---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 288
---

# Hamate

### Overview and Location

The hamate (Latin: *hook*) is a wedge-shaped bone situated in the distal row of the carpal bones within the wrist joint. It is positioned on the medial side of the wrist (ulnar side) and is highly distinctive due to a bony projection on its palmar surface known as the hook of the hamate (or hamulus). 

> [!warning] Diagram Alert
> anterior and posterior views of the wrist bones highlighting the hamate bone and the hook of the hamate

### Articulations

The hamate bone forms multiple articulations with surrounding carpal bones and metacarpal bones to provide structural stability to the medial aspect of the hand.

| Aspect / Direction | Articulating Bone | Type of Joint |
| :--- | :--- | :--- |
| **Proximal** | [[Lunate]] | Intercarpal joint |
| **Medial** | [[Triquetral]] | Intercarpal joint |
| **Lateral** | [[Capitate]] | Intercarpal joint |
| **Distal** | 4th metacarpal and 5th metacarpal | Carpometacarpal joint |

### Anatomical Features and Attachments

The most prominent anatomical feature of the hamate is its hook, which projects anteriorly (palmar) and laterally. This hook serves as a crucial anchor for ligaments and muscles, creating the medial border of the [[carpal tunnel]] and the lateral border of [[Guyon's canal]] (ulnar canal).

#### Ligamentous Attachments
*   **[[Flexor retinaculum]] (Transverse carpal ligament):** Attaches to the tip of the hook of the hamate (and the [[pisiform]] medially), converting the anterior concavity of the carpus into the carpal tunnel.
*   **Pisohamate ligament:** Connects the pisiform bone to the hook of the hamate, forming the floor of Guyon's canal.

#### Muscular Attachments
The hook of the hamate gives origin to the hypothenar muscles (muscles acting on the little finger):
1.  **[[Flexor digiti minimi brevis]]:** Arises from the hook of the hamate and the adjacent flexor retinaculum.
2.  **[[Opponens digiti minimi]]:** Arises from the hook of the hamate and the flexor retinaculum.

> [!warning] Diagram Alert
> palmar view of the hand showing the attachments of the flexor retinaculum, pisohamate ligament, and hypothenar muscles to the hook of the hamate

### Neurovascular Relations

The hamate is intimately related to the [[ulnar nerve]] and the ulnar artery:
*   **Guyon's canal (Ulnar canal):** A fibro-osseous tunnel situated between the pisiform and the hook of the hamate. The ulnar nerve and ulnar artery pass through this canal to enter the palm. 
*   As the ulnar nerve exits the canal, it divides into a superficial branch and a deep branch of the ulnar nerve. The deep branch dives between the hypothenar muscles, curving around the distal margin of the hook of the hamate alongside the [[deep palmar arch]].

### Clinical Anatomy

*   **Fracture of the hook of the hamate:** This is a relatively uncommon wrist fracture but is frequently seen in athletes who engage in racket sports, baseball, or golf. The injury occurs when the handle of the bat or racket directly impacts the hook during a powerful swing. 
*   *Presentation:* Characterized by pain and tenderness directly over the hypothenar eminence, worsened by grasping objects. 
*   *Complications:* A fracture here can injure the closely related ulnar nerve (especially its deep branch), leading to motor weakness in the intrinsic muscles of the hand. It can also damage the ulnar artery, potentially compromising the blood supply to the medial aspect of the hand.
*   **Guyon's canal syndrome:** Compression of the ulnar nerve as it passes between the pisiform and the hook of the hamate. This leads to tingling, numbness, and pain in the medial one and a half digits (the little finger and the medial half of the ring finger) and weakness of the intrinsic muscles of the hand.

### Mnemonic for Carpal Bones
To remember the position of the hamate among the carpal bones (from lateral to medial, proximal row then distal row):
**"She Looks Too Pretty, Try To Catch Her"**
*   **S**caphoid, **L**unate, **T**riquetral, **P**isiform (Proximal row)
*   **T**rapezium, **T**rapezoid, **C**apitate, **H**amate (Distal row)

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
