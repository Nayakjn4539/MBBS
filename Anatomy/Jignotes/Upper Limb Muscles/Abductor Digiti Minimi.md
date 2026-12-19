---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 413
---

# Abductor Digiti Minimi

### **Abductor Digiti Minimi (Upper Limb)**

The abductor digiti minimi is a small, superficial intrinsic muscle of the hand located on the medial border of the palm. It is one of the three primary muscles that form the flesh of the hypothenar eminence at the base of the little finger (fifth digit).

#### **Anatomical Attachments**
*   **Origin:** It arises primarily from the pisiform bone and from the tendon of the [[flexor carpi ulnaris]] muscle. 
*   **Insertion:** The muscle fibers travel distally and insert into the ulnar (medial) side of the base of the proximal phalanx of the little finger.

#### **Nerve Supply**
*   The muscle is innervated by the **deep branch of ulnar nerve** (Root values: C8, T1).

#### **Action**
*   **Primary Action:** It acts to abduct the little finger away from the midline of the hand (which passes through the third digit/middle finger) at the metacarpophalangeal joint.

#### **Topographical Relations**
*   **Superficial:** Covered by the skin, superficial fascia, and the thin [[palmaris brevis]] muscle. 
*   **Medial:** Forms the most medial contour of the hypothenar eminence.
*   **Lateral:** Positioned immediately medial to the flexor digiti minimi muscle. 
*   **Deep:** Lies superficial to the [[opponens digiti minimi]] muscle. 

> [!warning] Diagram Alert
> Anterior view of the palm showing the hypothenar eminence muscles with the abductor digiti minimi highlighted from the pisiform bone to the proximal phalanx of the little finger

#### **Summary Table: Abductor Digiti Minimi**

| Feature | Description |
| :--- | :--- |
| **Muscle Group** | Hypothenar eminence muscles |
| **Origin** | Pisiform bone |
| **Insertion** | Base of the proximal phalanx of the little finger (medial aspect) |
| **Innervation** | Deep branch of ulnar nerve |
| **Action** | Abducts the little finger |

#### **Clinical Anatomy**
*   **[[Ulnar Nerve Injury]]:** Because the abductor digiti minimi is supplied by the [[ulnar nerve]], an injury to this nerve at the wrist (e.g., compression within [[Guyon's canal]] or a laceration) will lead to paralysis of this muscle. 
*   **Clinical Presentation:** Paralysis results in the loss of ability to abduct the little finger against resistance. Over time, denervation leads to profound wasting and flattening of the hypothenar eminence. 
*   **Testing the Muscle:** The physician asks the patient to abduct the little finger against resistance. A palpable hardening of the hypothenar eminence confirms normal function of the abductor digiti minimi and an intact deep branch of ulnar nerve.

> **Mnemonic for Hypothenar Muscles:**
> **A**ll **F**or **O**ne
> *   **A**bductor digiti minimi (most medial)
> *   **F**lexor digiti minimi (lateral to abductor)
> *   **O**pponens digiti minimi (deep to both)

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
