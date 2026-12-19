---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Nerve
up: 352
---

# Cutaneous Innervation of Upper Limb

### Overview of Cutaneous Innervation
The skin of the Upper Limb is supplied by 15 sets of cutaneous nerves. The vast majority of these nerves are derived from the Brachial plexus, while the remaining are derived from the [[Cervical plexus]] and the second intercostal nerve. 
Aside from providing somatosensory innervation (pain, touch, temperature, and pressure), these cutaneous nerves carry Sympathetic fibers that exert three main effects on the skin:
*   **Sudomotor**: Increases sweat secretion from [[Sweat glands]].
*   **Vasomotor**: Narrows the arterioles of the skin (vasoconstriction).
*   **Pilomotor**: Contracts the Arrector pilorum muscles to make the hair stand erect.

> [!warning] Diagram Alert
> schematic representation of cutaneous nerve distribution on the anterior and posterior aspects of the upper limb

### Region-Wise Cutaneous Innervation

#### Pectoral Region and Shoulder
*   **Upper Pectoral Region & Upper Deltoid**: Supplied by the Supraclavicular nerves (C3, C4), which originate from the Cervical plexus.
*   **Lower Deltoid**: Supplied by the Upper lateral cutaneous nerve of arm (C5, C6), a continuation of the posterior branch of the [[Axillary nerve]].

#### Arm (Brachium)
*   **Upper Medial Arm & Axilla**: Supplied by the Intercostobrachial nerve (T2), which is the lateral cutaneous branch of the second intercostal nerve.
*   **Lower Medial Arm**: Supplied by the Medial cutaneous nerve of arm (T1, T2), a branch of the medial cord of the Brachial plexus.
*   **Lower Lateral Arm**: Supplied by the Lower lateral cutaneous nerve of arm (C5, C6), a branch of the [[Radial nerve]].
*   **Posterior Arm**: Supplied by the Posterior cutaneous nerve of arm (C5), a branch of the Radial nerve given off in the [[Axilla]].

#### Forearm (Antebrachium)
*   **Lateral Forearm**: Supplied by the Lateral cutaneous nerve of forearm (C5, C6), which is the direct continuation of the [[Musculocutaneous nerve]].
*   **Medial Forearm**: Supplied by the Medial cutaneous nerve of forearm (C8, T1), a branch from the medial cord of the Brachial plexus.
*   **Posterior Forearm**: Supplied by the Posterior cutaneous nerve of forearm (C6-C8), a branch of the Radial nerve.

#### Hand and Digits
The innervation of the hand requires distinct mapping for the palm, dorsum, and digits. 
*   **Palm**:
    *   *Lateral two-thirds*: Palmar cutaneous branch of median nerve (C6, C7).
    *   *Medial one-third*: Palmar cutaneous branch of ulnar nerve (C8).
*   **Dorsum of Hand**:
    *   *Lateral half*: Superficial terminal branch of radial nerve (C6, C7).
    *   *Medial half*: Dorsal branch of ulnar nerve (C8).
*   **Digits (Palmar surface and dorsal surface of distal phalanges including nail beds)**:
    *   *Lateral 3.5 digits*: Palmar digital branch of median nerve (C7).
    *   *Medial 1.5 digits*: Palmar digital branch of ulnar nerve (C7, C8).

### Summary of Cutaneous Nerves of the Upper Limb

| Region | Nerve | Root Value | Source/Derived From |
| :--- | :--- | :--- | :--- |
| **Upper pectoral & deltoid** | Supraclavicular nerves | C3, C4 | Cervical plexus |
| **Upper medial arm** | Intercostobrachial nerve | T2 | 2nd Intercostal nerve |
| **Lower medial arm** | Medial cutaneous nerve of arm | T1, T2 | Medial cord |
| **Upper lateral arm** | Upper lateral cutaneous nerve of arm | C5, C6 | Axillary nerve |
| **Lower lateral arm** | Lower lateral cutaneous nerve of arm | C5, C6 | Radial nerve |
| **Posterior arm** | Posterior cutaneous nerve of arm | C5 | Radial nerve |
| **Lateral forearm** | Lateral cutaneous nerve of forearm | C5, C6 | Musculocutaneous nerve |
| **Medial forearm** | Medial cutaneous nerve of forearm | C8, T1 | Medial cord |
| **Posterior forearm** | Posterior cutaneous nerve of forearm | C6-C8 | Radial nerve |
| **Palm (lateral 2/3)** | Palmar cutaneous branch of median nerve | C6, C7 | [[Median nerve]] |
| **Palm (medial 1/3)** | Palmar cutaneous branch of ulnar nerve | C8 | [[Ulnar nerve]] |
| **Dorsum (lateral 1/2)** | Superficial terminal branch of radial nerve| C6, C7 | Radial nerve |
| **Dorsum (medial 1/2)** | Dorsal branch of ulnar nerve | C8 | Ulnar nerve |
| **Lateral 3.5 digits** | Palmar digital branch of median nerve | C7 | Median nerve |
| **Medial 1.5 digits** | Palmar digital branch of ulnar nerve | C7, C8 | Ulnar nerve |

### Dermatomes of the Upper Limb
A [[Dermatome]] is the specific area of skin supplied by a single spinal segment (including both its dorsal and ventral rami). In the limbs, dermatomes follow an orderly numerical sequence but exhibit significant overlapping. Because of this overlap, the sensory loss following damage to a single nerve root is much less than the total distribution area of that dermatome.

> [!warning] Diagram Alert
> illustration of the dermatomes of the upper limb showing anterior and posterior aspects with axial lines

**Key Dermatome Distribution:**
*   **C3, C4**: Tip of the shoulder and upper pectoral region.
*   **C5**: Lateral aspect of the arm.
*   **C6**: Lateral aspect of the forearm and the thumb.
*   **C7**: Middle three fingers (index, middle, ring) and the central part of the hand.
*   **C8**: Medial aspect of the forearm and the little finger.
*   **T1**: Medial side of the lower arm.
*   **T2**: Chest, axilla, and upper medial part of the arm.

*Mnemonic to remember distal dermatomes:*
**"C6 shoots the thumb (like a 6-shooter gun), C7 gives the middle finger to heaven, and C8 makes a little fist (little finger)."**

#### Axial Lines
During embryonic development, the limb buds elongate, causing central dermatomes (C7, C8) to be pulled distally and buried proximally. The lines where non-contiguous dermatomes meet, with minimal or no sensory overlap, are called **axial lines**.
*   **Ventral axial line**: Ends close to the Wrist joint on the anterior aspect.
*   **Dorsal axial line**: Ends close to the [[Elbow joint]] on the posterior aspect.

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
