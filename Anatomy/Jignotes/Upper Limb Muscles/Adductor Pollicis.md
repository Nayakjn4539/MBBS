---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 416
---

# Adductor Pollicis

**Overview**
The adductor pollicis is a powerful intrinsic muscle of the hand, primarily responsible for the adduction of the thumb. Although it is located adjacent to the thenar eminence, it is distinctly separate in its innervation and compartmentalization, playing a crucial role in providing the power needed for strong grasping and gripping actions.

> [!warning] Diagram Alert
> Anatomy of the hand showing the oblique and transverse heads of the adductor pollicis, along with the deep palmar arch and ulnar nerve

### Origin and Insertion
The muscle is uniquely structured with two distinct heads: the oblique head and the transverse head.

| Muscle Head | Origin | Insertion |
| :--- | :--- | :--- |
| **Oblique head** | Palmar surfaces of the capitate bone and the bases of the 2nd and 3rd metacarpal bones | Medial side of the base of the proximal phalanx of the thumb |
| **Transverse head** | Palmar surface of the shaft of the 3rd metacarpal bone | Medial side of the base of the proximal phalanx of the thumb |

### Neurovascular Supply
*   **Nerve Supply:** It is exclusively innervated by the **deep branch of ulnar nerve** (Root values: C8, T1). The deep branch of ulnar nerve terminates by supplying this specific muscle.
*   **Blood Supply:** Primarily supplied by the **[[deep palmar arch]]**. The radial artery enters the palm by passing between the two heads of the first dorsal interosseous muscle and then dives between the two heads of the adductor pollicis to form the deep palmar arch.

### Key Topographical Relations
*   **Anterior (Palmar) Relation:** The deep palmar arch and the deep branch of ulnar nerve lie directly on its anterior surface, resting in the concavity of the muscle.
*   **Posterior Relation:** The muscle rests against the deeply placed interossei muscles and the metacarpal bones.
*   **Fascial Spaces:** The transverse head of the adductor pollicis forms the posterior boundary (floor) of the [[midpalmar space]].

### Actions and Functions
*   **Primary Action:** Adducts the thumb towards the middle digit (bringing it firmly across the palm).
*   **Functional Role:** It provides the primary power for **grasping and gripping actions** (e.g., holding a heavy book, turning a key, or firmly pinching an object).

### Clinical Anatomy: Froment's Sign
The functional integrity of the adductor pollicis and the [[ulnar nerve]] is assessed clinically using the **Book Test**, which evaluates the presence of **Froment's sign**.
*   **Procedure:** The patient is asked to tightly grasp a piece of paper or a thin book between the thumb and the index finger while the examiner attempts to pull it away.
*   **Normal Response:** The patient holds the paper flatly using strong adduction powered by a healthy adductor pollicis.
*   **Positive Froment's sign (Abnormal):** If the ulnar nerve is damaged (ulnar nerve palsy), the adductor pollicis is paralyzed. The patient intuitively compensates for the loss of adduction by markedly curling or flexing the interphalangeal joint of the thumb. This compensatory flexion is driven by the **[[flexor pollicis longus]]**, which remains intact because it is innervated by the **[[anterior interosseous nerve]]** (a branch of the [[median nerve]]).

*Mnemonic to remember the origin of the two heads:*
*   **O**blique head = **O**riginates from **C**arpal (capitate bone) & **M**etacarpals (**2** & **3**).
*   **T**ransverse head = **T**hird metacarpal only.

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
