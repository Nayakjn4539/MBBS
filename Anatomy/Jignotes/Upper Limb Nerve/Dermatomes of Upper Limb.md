---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Nerve
up: 353
---

# Dermatomes of Upper Limb

### Definition and Embryological Basis

A [[dermatome]] is defined as the specific area of skin supplied by a single spinal segment through a pair of right and left spinal nerves, encompassing both its dorsal ramus and ventral ramus.

The arrangement of [[dermatomes]] in the upper limb follows a highly organized, numerical sequence dictated by the embryological development of the limb buds. 
*   **Limb Bud Development:** The upper limb bud emerges from the body wall in the area supplied by the lateral cutaneous branches of the anterior primary rami of the lower cervical spinal nerves and first thoracic spinal nerve.
*   **Preaxial and Postaxial Borders:** The developing limb bud possesses a cephalic border (known as the preaxial border) and a caudal border (known as the postaxial border).
*   **Structural Alignment:** In the fully developed upper limb, the thumb and [[radius]] lie along the preaxial border, whereas the little finger and [[ulna]] lie along the postaxial border.

> [!warning] Diagram Alert
> Anterior and posterior views of the upper limb illustrating the segmental distribution of dermatomes from C3 to T2 and the ventral and dorsal axial lines

### Segmental Distribution of Upper Limb Dermatomes

The cutaneous innervation of the upper limb is primarily derived from the spinal segments C5 through T1, with contributions from C3, C4, and T2. The distribution progresses in a numerical sequence down the lateral (preaxial) side of the limb, into the hand, and then back up the medial (postaxial) side.

| Spinal Segment | Dermatome Territory / Area of Distribution |
| :--- | :--- |
| **C3, C4** | Tip of the shoulder and upper part of the pectoral region. |
| **C5** | Lateral aspect of arm (lower half of the deltoid muscle area). |
| **C6** | Lateral aspect of forearm and the thumb. |
| **C7** | Middle three digits (index finger, middle finger, ring finger) and the adjoining area of the palm and dorsum of hand. |
| **C8** | Medial aspect of forearm and the little finger. |
| **T1** | Medial side of arm (specifically the lower part). |
| **T2** | Chest, [[axilla]], and the upper part of the medial arm (via the intercostobrachial nerve). |

*Note: The overlapping of contiguous dermatomes is considerable. Therefore, the area of sensory loss following damage to a single spinal nerve or nerve root is significantly smaller than the anatomical distribution of that dermatome.*

### Axial Lines

Because the central dermatomes (such as C7) get pulled distally as the limb elongates during development, they are completely buried proximally. The theoretical lines where non-contiguous dermatomes (e.g., C5 and T1) meet are known as axial lines.
*   **Characteristic:** Overlapping of cutaneous nerve supply across axial lines is minimal.
*   **Ventral Axial Line:** Runs down the anterior surface of the limb and ends close to the wrist joint.
*   **Dorsal Axial Line:** Runs down the posterior surface of the limb and ends close to the [[elbow joint]].

### Clinical Anatomy of Dermatomes

Understanding dermatomes is highly critical in neurology and orthopedics for localizing spinal cord lesions or nerve root compression.

*   **Localization of Lesions:** The segmental level of damage to the [[spinal cord]] or nerve roots can be precisely determined by testing the skin for touch, pain, and temperature using a pin or piece of cotton. 
*   **Peripheral Nerve vs. Dermatomal Loss:** It is vital to differentiate between a peripheral nerve lesion and a spinal root lesion. Injury to a peripheral nerve (e.g., [[radial nerve]]) produces a sensory deficit matching its specific branching pattern, whereas injury to a spinal nerve root produces a sensory deficit strictly following the dermatome pattern.
*   **Complete Anesthesia:** Due to the extensive overlap of sensory fibers, at least three contiguous spinal nerves must be sectioned to produce a region of complete cutaneous anesthesia. The overlap for painful and thermal sensations is notably greater than for tactile sensations.
*   **Herpes Zoster (Shingles):** This viral infection targets the posterior root ganglia and produces a vesicular rash and severe pain strictly localized along the distribution of a specific dermatome.

### Funny Mnemonic for Upper Limb Dermatomes
To easily remember the hand dermatomes, use the **"Three Finger Gun"** rule:
*   **C6:** Shoots the **Thumb** (Make a '6' with your thumb and index finger)
*   **C7:** Shoots the **Middle finger** (Longest finger, lucky number 7)
*   **C8:** Points to the **Little finger** (8 looks like a tiny snowman, little finger is the tiny digit)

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
