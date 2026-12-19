---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 920
---

# Adductor Hallucis

### Adductor Hallucis Muscle

The **Adductor Hallucis** is an intrinsic muscle of the foot, prominently located in the third layer of the sole. It is uniquely structured with two distinct heads (oblique and transverse) and plays a vital role in both the movement of the big toe and the structural stability of the foot's arches.

> [!warning] Diagram Alert
> Origin, insertion, and the oblique and transverse heads of the adductor hallucis muscle in the third layer of the sole

#### Origin
The muscle arises via two separate bellies that originate from different locations within the deep plantar aspect of the foot:
*   **Oblique Head:** This is the larger, thick, and fleshy part of the muscle. It originates from the bases of the 2nd, 3rd, and 4th metatarsal bones, as well as from the fibrous sheath surrounding the tendon of the [[peroneus longus]].
*   **Transverse Head:** This is a small, flat, and narrow band of muscle fibers. It distinctively has **no bony origin**. Instead, it arises from the deep transverse metatarsal ligaments and the plantar ligaments of the metatarsophalangeal (MTP) joints of the 3rd, 4th, and 5th toes. 

#### Insertion
The fibers from both the oblique and transverse heads converge laterally as they travel distally. They insert together into the lateral side of the base of the proximal phalanx of the great toe (hallux). At its insertion, the tendon intimately blends with the lateral tendon of the [[flexor hallucis brevis]] muscle.

#### Nerve Supply
The adductor hallucis is innervated by the **deep branch** of the [[lateral plantar nerve]], which carries fibers from the spinal segments S2 and S3. 

#### Actions and Functions
*   **Adduction:** As the name implies, its primary action is the adduction of the great toe, pulling it laterally toward the second toe.
*   **Flexion:** It assists in the flexion of the proximal phalanx of the great toe at the metatarsophalangeal joint.
*   **Arch Support:** The transverse head functions as a dynamic "tie-beam" across the forefoot. By holding the heads of the metatarsals together, it provides critical support for maintaining the anterior transverse arch of the foot during weight-bearing.

#### Clinical Anatomy
*   **Hallux Abducto Valgus (Bunion):** The adductor hallucis is considered a major deforming force in the development of *hallux valgus* (commonly known as a bunion). The continuous lateral pull of the muscle exacerbates the lateral deviation of the big toe. During surgical correction for severe bunion deformities, a distal soft tissue release often involves surgically releasing the adductor hallucis tendon to restore normal alignment.

### Summary Table

| Feature | Description |
| :--- | :--- |
| **Origin (Oblique Head)** | Bases of 2nd, 3rd, 4th metatarsals and the sheath of the peroneus longus tendon. |
| **Origin (Transverse Head)** | Deep transverse metatarsal ligaments and plantar ligaments of 3rd, 4th, and 5th MTP joints (no bony origin). |
| **Insertion** | Lateral side of the base of the proximal phalanx of the great toe (with the lateral head of flexor hallucis brevis). |
| **Nerve Supply** | Deep branch of the lateral plantar nerve (S2, S3). |
| **Action** | Adducts the great toe, assists in flexing the proximal phalanx, and supports the transverse arch. |

#### Mnemonic for the 3rd Layer of the Sole
To quickly remember the three muscles located in the **3rd layer** of the foot, just think of the word **FAD**:
*   **F**lexor hallucis brevis
*   **A**dductor hallucis
*   **D**igiti minimi flexor (Flexor digiti minimi brevis)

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
