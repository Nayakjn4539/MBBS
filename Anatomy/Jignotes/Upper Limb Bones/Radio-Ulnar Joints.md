---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 298
---

# Radio-Ulnar Joints

The [[radius]] and [[ulna]] are connected to each other at three distinct articulations: the superior radioulnar joint, the middle radioulnar joint, and the inferior radioulnar joint. Together, they allow for the specialized forearm movements that are essential for manipulating objects in space.

> [!warning] Diagram Alert
> Anterior and posterior views of the articulated radius and ulna highlighting the superior, middle, and inferior radioulnar joints

#### 1. Superior Radio-Ulnar Joint
*   **Type:** Pivot type of synovial joint.
*   **Articular Surfaces:** Formed by the circumference of the head of radius rotating within an osseofibrous ring. This ring is formed by the radial notch of the ulna and the annular ligament.
*   **Key Ligaments:** 
    *   ***Annular ligament:*** Forms four-fifths of the osseofibrous ring and holds the head of the radius in place. It is attached to the margins of the radial notch of the ulna and is continuous with the capsule of the [[elbow joint]].
    *   ***Quadrate ligament:*** Extends from the neck of radius to the lower margin of the radial notch of the ulna.
*   **Blood Supply:** Anastomoses around the lateral side of the elbow joint.
*   **Nerve Supply:** Innervated by the [[musculocutaneous nerve]], [[median nerve]], and [[radial nerve]].

#### 2. Inferior Radio-Ulnar Joint
*   **Type:** Pivot type of synovial joint.
*   **Articular Surfaces:** Formed by the head of ulna articulating with the ulnar notch of the radius.
*   **Capsule and Ligaments:**
    *   ***Joint Capsule:*** Surrounds the joint. The weak upper part is evaginated by the synovial membrane to form a pouch called the recessus sacciformis in front of the interosseous membrane.
    *   ***Triangular fibrocartilaginous articular disc:*** Acts as the prime intrinsic stabilizer. The apex is attached to the base of the styloid process of ulna, and the base attaches to the lower margin of the ulnar notch of the radius.
*   **Blood Supply:** Anterior and posterior interosseous arteries.
*   **Nerve Supply:** Anterior and posterior interosseous nerves.

#### 3. Middle Radio-Ulnar Joint
*   **Type:** Syndesmosis.
*   **Structure:** Consists of the interosseous membrane that connects the shafts of the radius and ulna. It is attached to the interosseous borders of these bones.
*   **Functions of the Interosseous Membrane:**
    1.  Binds the radius and ulna to each other.
    2.  Provides broad surface attachments for many deep muscles of the forearm.
    3.  Transmits forces, including weight, applied from the hand to the radius over to the ulna. 

> [!warning] Diagram Alert
> Cross-section of the forearm demonstrating the interosseous membrane bridging the shafts of the radius and ulna

#### Summary Comparison Table

| Feature | Superior Radioulnar Joint | Inferior Radioulnar Joint |
| :--- | :--- | :--- |
| **Type** | Pivot type of synovial joint | Pivot type of synovial joint |
| **Articular Surfaces** | Circumference of head of radius & radial notch of ulna | Head of ulna & ulnar notch of radius |
| **Major Ligament/Disc** | Annular ligament and Quadrate ligament | Triangular fibrocartilaginous articular disc |
| **Blood Supply** | Anastomoses around lateral side of elbow joint | Anterior and posterior interosseous arteries |
| **Nerve Supply** | Musculocutaneous nerve, median nerve, radial nerve | Anterior and posterior interosseous nerves |

#### Movements of the Radio-Ulnar Joints
The superior and inferior radioulnar joints act as a functional unit to permit the rotatory movements of **supination** and **pronation**.
*   **Supination:** The radius and ulna lie parallel to each other. This is powered mainly by the [[biceps brachii]] (against resistance) and the [[supinator]] muscle.
*   **Pronation:** The radius crosses over the ulna to lie diagonally. Powered by muscles such as the [[pronator teres]] and [[pronator quadratus]].

> **Mnemonic for Supination and Pronation:** 
> *“Giving is pronation, receiving is supination. Picking up food with digits is pronation, putting it in the mouth is supination.”* 
> Also, think of holding a **SOUP** bowl in your palm to remember **SUP**ination!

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
