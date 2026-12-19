---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 418
---
# Interossei

### Interossei Muscles of Hand

The interossei muscles are a group of small, intrinsic muscles located in the interosseous spaces between the metacarpal bones of the hand. They play a crucial role in fine motor movements, gripping, and adjusting the hand during skilled activities. They are divided into two distinct groups: **Palmar interossei** and **Dorsal interossei**.

> [!warning] Diagram Alert
> Palmar and dorsal interossei muscles showing their origins from the metacarpal bones and insertions into the extensor expansion of the digits

---

#### 1. Palmar Interossei (PI)
These are **four** small, **unipennate muscles** located on the palmar aspect of the metacarpals. 
*   **Unique Feature**: The **middle finger** is devoid of palmar interossei because it serves as the central axis of the hand for adduction and abduction.
*   *Note*: The first palmar interosseous (associated with the thumb) is often rudimentary and sometimes considered a part of the [[flexor pollicis brevis]] or [[adductor pollicis]].

#### 2. Dorsal Interossei (DI)
These are **four** strong, **bipinnate muscles** located on the dorsal aspect of the hand.
*   **Unique Feature**: The **middle finger** receives two dorsal interossei (the 2nd and 3rd DI). The **thumb** and **little finger** are devoid of dorsal interossei.

---

### Muscle Attachments and Innervation

| Muscle Group | Structure Type | Origin | Insertion | Nerve Supply | Action |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Palmar interossei** (1st to 4th) | Unipennate | Sides of the shafts of the 1st, 2nd, 4th, and 5th metacarpal bones (arise from one bone each). | Extensor hoods (dorsal digital expansions) and base of the proximal phalanx of thumb, index, ring, and little fingers. | Deep branch of the **[[ulnar nerve]]** (C8, T1). | **Adduction** of digits towards the middle finger; Flexion at MCP joints; Extension at IP joints. |
| **Dorsal interossei** (1st to 4th) | Bipinnate | Adjacent sides of the shafts of two adjacent metacarpal bones. | Extensor hoods (dorsal digital expansions) and base of the proximal phalanx of index, middle (receives two), and ring fingers. | Deep branch of the **ulnar nerve** (C8, T1). | **Abduction** of digits away from the middle finger; Flexion at MCP joints; Extension at IP joints. |

---

### Major Actions
The interossei function primarily as fine-tuners of digit positioning:
1.  **Abduction and Adduction**: Acting at the metacarpophalangeal joint (MCP joint), the dorsal group abducts the fingers, while the palmar group adducts them.
2.  **Complex Flexion/Extension**: Through their insertion into the [[dorsal digital expansion]] (extensor expansion), both groups work synergistically with the [[lumbricals]] to **flex** the metacarpophalangeal joint and **extend** the interphalangeal joint (PIP and DIP joints).

> **Mnemonic for Actions of Interossei:**
> **PAD** and **DAB**
> *   **P**almar interossei **AD**duct (bring fingers together)
> *   **D**orsal interossei **AB**duct (spread fingers apart)

---

### Clinical Anatomy & Testing

**1. Clinical Testing of Interossei**
*   **Card test**: Used to evaluate the strength of the **palmar interossei**. The patient is asked to hold a piece of card firmly between two extended fingers while the examiner tries to pull it out. Resistance to pulling indicates intact adduction.
*   **Egawa test**: Used to evaluate the strength of the **dorsal interossei**. With the palm placed flat on a table, the patient is asked to move the extended middle finger side-to-side. Inability to do so indicates weakness/paralysis of the dorsal interossei.

**2. Paralysis of Interossei**
*   **[[Ulnar nerve injury]]**: Since all interossei are innervated by the deep branch of the ulnar nerve, a lesion to this nerve (e.g., at the wrist or elbow) severely compromises hand function.
*   **Claw hand Deformity**: Paralysis of the interossei and medial two lumbricals removes the primary flexors of the MCP joints and extensors of the IP joints. This leads to unopposed action of the long extensors and flexors, resulting in hyperextension at the metacarpophalangeal joint and flexion at the interphalangeal joint. The "clawing" is most pronounced in the ring and little fingers (ulnar claw).

---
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
