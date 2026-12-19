---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 325
---
# Hypothenar Space

The hypothenar space (also known as the hypothenar compartment) is one of the designated fascial muscle compartments of the hand. It is located on the medial (ulnar) side of the palm, situated deep to the skin and subcutaneous tissue, and forms the fleshy swelling known as the hypothenar eminence at the base of the little finger. 

Unlike the [[midpalmar space]] and [[thenar space]], which are potential fascial spaces prone to major abscess formation, the hypothenar space is a tightly enclosed fascial compartment primarily containing muscles, nerves, and vessels.

> [!warning] Diagram Alert
> Cross-section of the hand showing the fascial compartments including the hypothenar space, thenar space, and midpalmar space separated by palmar septa

---

#### Boundaries of the Hypothenar Space

The compartment is well-circumscribed by distinct fascial layers:
*   **Anterior (Superficial):** Formed by the hypothenar fascia (a continuation of the deep fascia of the hand/palmar aponeurosis).
*   **Posterior (Deep):** The fifth metacarpal bone and the fascia covering the palmar interosseous muscles.
*   **Lateral (Radial):** The medial palmar septum, which firmly attaches to the fifth metacarpal bone and separates the hypothenar space from the adjacent midpalmar space.
*   **Medial (Ulnar):** The blending of the superficial and deep fasciae along the ulnar border of the hand.

---

#### Contents of the Hypothenar Space

The contents of this space comprise the intrinsic muscles of the little finger (the hypothenar muscles), along with their neurovascular supply. 

**1. Hypothenar Muscles**
These muscles control the fine movements of the little finger.
*   **[[Abductor digiti minimi]]**: The most medial and superficial muscle. Pulls the little finger away from the other digits.
*   **[[Flexor digiti minimi brevis]]**: Located just lateral to the abductor. Flexes the little finger at the metacarpophalangeal joint.
*   **[[Opponens digiti minimi]]**: Situated deep to the abductor and flexor muscles. It laterally rotates and draws the fifth metacarpal bone anteriorly (opposition).

*(Note: The [[palmaris brevis]] is a subcutaneous muscle that lies in the superficial fascia overlying the hypothenar eminence, technically sitting superficial to the hypothenar compartment itself).*

> **Mnemonic for Hypothenar Muscles:**
> **A**ll **F**or **O**ne (from superficial to deep/lateral)
> *   **A**bductor digiti minimi
> *   **F**lexor digiti minimi brevis
> *   **O**pponens digiti minimi

**2. Neurovascular Bundle**
*   **Nerve Supply:** The muscles within this space are exclusively innervated by the **deep branch of the ulnar nerve**. (The superficial branch of the ulnar nerve supplies the overlying palmaris brevis and the skin).
*   **Blood Supply:** The **deep palmar branch of the ulnar artery** accompanies the deep branch of the ulnar nerve to supply the musculature and contribute to the [[deep palmar arch]].

---

#### Clinical Anatomy

**1. [[Compartment Syndrome]] of the Hand**
*   The hand contains 10 enclosed fascial compartments (including the hypothenar compartment).
*   Trauma, crush injuries, or burns can lead to bleeding or edema within the hypothenar space. 
*   Because the medial palmar septum is rigid, pressure rapidly builds up, compressing the [[ulnar nerve]] and local vessels. This requires urgent surgical decompression (fasciotomy) to prevent ischemic necrosis of the hypothenar muscles.

**2. Space Infections**
*   Infections in the hypothenar space are relatively rare compared to midpalmar space infections or thenar space infections.
*   When an abscess forms here, it usually remains localized to the hypothenar eminence due to the strong boundaries of the medial palmar septum. The patient will present with localized swelling, severe throbbing pain, and extreme tenderness over the medial aspect of the palm.

**3. Guyon's Canal Syndrome**
*   The ulnar nerve enters the hand through [[Guyon's canal]] (ulnar canal), situated just proximal to the hypothenar space. Compression of the nerve here (e.g., from cycling or a fractured hook of hamate) can lead to weakness, atrophy, or paralysis of the hypothenar muscles, resulting in a flattened hypothenar eminence.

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
