---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 409
---

# Thenar Muscles

### Anatomy of the Thenar Muscles

The thenar muscles are a group of short intrinsic muscles of the hand that form the fleshy prominence at the base of the thumb, known as the thenar eminence. These muscles are primarily responsible for the fine, precision movements of the thumb, such as opposition, flexion, and abduction. 

While three muscles strictly form the thenar eminence, a fourth muscle, the [[adductor pollicis]], is functionally grouped with them despite lying in a deeper anatomical plane with a different nerve supply.

> [!warning] Diagram Alert
> diagram showing the anterior view of the palm highlighting the thenar muscles including abductor pollicis brevis flexor pollicis brevis opponens pollicis and adductor pollicis

#### The Muscles of the Thenar Compartment
1. **[[Abductor pollicis brevis]]**
2. **[[Flexor pollicis brevis]]**
3. **[[Opponens pollicis]]**
4. **Adductor pollicis** 

---

### Attachments, Innervation, and Actions

| Muscle | Origin | Insertion | Innervation | Action |
| :--- | :--- | :--- | :--- | :--- |
| **Abductor pollicis brevis** | [[Flexor retinaculum]], tubercles of the [[scaphoid]] and [[trapezium]] | Lateral side of the base of the proximal phalanx of the thumb and the extensor hood | [[Median nerve]] (C8, T1) via its recurrent branch | Abducts the thumb at the metacarpophalangeal joint |
| **Flexor pollicis brevis** | Flexor retinaculum and tubercle of the trapezium | Lateral side of the base of the proximal phalanx of the thumb and the extensor hood | Median nerve (C8, T1) via its recurrent branch | Flexes the thumb at the metacarpophalangeal joint |
| **Opponens pollicis** | Flexor retinaculum and tubercle of the trapezium | Lateral margin and adjacent palmar surface of the 1st metacarpal | Median nerve (C8, T1) via its recurrent branch | Medially rotates the 1st metacarpal to facilitate opposition of the thumb |
| **Adductor pollicis** | **Transverse head:** Anterior shaft of the 3rd metacarpal<br>**Oblique head:** Bases of the 2nd and 3rd [[metacarpals]] and adjacent carpal bones | Medial side of the base of the proximal phalanx of the thumb and the extensor hood | Deep branch of the [[ulnar nerve]] (C8, T1) | Adducts the thumb at the metacarpophalangeal joint |

---

### Nerve Supply Highlights
*   **Median Nerve**: The three true thenar muscles (abductor pollicis brevis, flexor pollicis brevis, and opponens pollicis) are supplied by the recurrent branch of the median nerve. 
*   **Ulnar Nerve**: The adductor pollicis is exclusively innervated by the deep branch of the ulnar nerve.

---

### Clinical Anatomy and Pathology

#### Carpal Tunnel Syndrome
Compression of the median nerve as it passes through the [[carpal tunnel]] significantly affects the thenar muscles. This entrapment neuropathy leads to weakness, loss of function, and noticeable visible wasting (atrophy) of the thenar eminence. 

#### Ape Thumb Deformity (Monkey-like Hand)
Injury to the median nerve results in a characteristic clinical presentation known as the ape thumb deformity. Because the thenar eminence muscles atrophy, the thumb falls back in line with the other fingers due to the unopposed action of the thumb adductors and extensors. 

#### Traumatic Lacerations
The recurrent branch of the median nerve lies very superficially as it curls around the distal border of the flexor retinaculum. It is highly susceptible to being severed in knife wounds or glass lacerations across the base of the thenar eminence.

---

### Clinical Testing of Thenar Muscles

*   **Pen/Pencil Test (Tests Abductor pollicis brevis)**: The patient is asked to lay their hand flat on a table with the palm facing upward. The physician holds a pen horizontally directly above the palm. The patient is instructed to touch the pen with their thumb. An inability to do so indicates weakness or paralysis of the muscle.
*   **Opposition Test (Tests Opponens pollicis)**: The patient is instructed to touch the tip of their thumb to the tips or proximal phalanges of the 2nd to 5th digits. A failure to execute this rotation and pinch mechanism indicates a defect.
*   **Book Test / Froment's Sign (Tests Adductor pollicis and Ulnar Nerve)**: The patient is asked to tightly grasp a book or a piece of paper between their thumb and index finger. If the adductor pollicis is paralyzed, the patient cannot keep the thumb flat; instead, the thumb curls or flexes at the interphalangeal joint. This curling is a compensatory action driven by the [[flexor pollicis longus]], which remains intact as it is supplied by the [[anterior interosseous nerve]] (a branch of the median nerve).

---

### Mnemonic for Intrinsic Hand Muscles

To easily remember which intrinsic muscles of the hand are innervated by the median nerve, use the mnemonic **"The LOAF muscles"**:
*   **L** - [[Lumbricals]] (1st and 2nd)
*   **O** - Opponens pollicis
*   **A** - Abductor pollicis brevis
*   **F** - Flexor pollicis brevis

*(All other intrinsic muscles of the hand, including the adductor pollicis, are supplied by the ulnar nerve).*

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
