---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Muscles
up: 700
---

# Obturator Fascia

### Definition and Overview
The obturator fascia is a well-differentiated layer of the **parietal pelvic fascia** that covers the pelvic (medial) surface of the obturator internus muscle. It acts as a crucial structural and functional partition connecting the pelvic cavity with the perineum.

### Anatomical Attachments
*   **Superiorly:** It is connected to the posterior part of the arcuate line of the ilium, where it is continuous with the iliac fascia.
*   **Anteriorly:** It attaches to the posterior aspect of the pubis. It arches below the obturator vessels and nerve, investing the obturator canal.
*   **Posteriorly:** It is continuous with the periosteum of the hip bone and the piriformis fascia.
*   **Inferiorly:** It merges with the fasciae of the muscles of the deep perineal space.

### Morphological Divisions
The fascia is morphologically divided into two distinct zones by a prominent linear thickening known as the **tendinous arch of the [[levator ani]]**.
*   **Above the Tendinous Arch (Superior portion):** The fascia is relatively thin and effectively functions merely as the epimysium of the underlying obturator internus muscle.
*   **Below the Tendinous Arch (Inferior portion):** The fascia is distinctly thicker and markedly aponeurotic. This lower segment forms the lateral wall of the ischio-anal fossa in the perineum.

### Key Modifications and Associated Structures

#### 1. Tendinous Arch of Levator Ani
*   This is a thickened, linear fibrotic band (*arcus tendineus*) running horizontally across the obturator fascia.
*   **Function:** It provides a firm origin for the *iliococcygeus* and *pubococcygeus* muscle fibers of the pelvic diaphragm.

#### 2. The [[Pudendal Canal]] (Alcock's Canal)
*   Located in the lower part of the obturator fascia, running along the lateral wall of the ischio-anal fossa.
*   **Formation:** It is formed either as a space between the obturator fascia and the lunate fascia or by a direct splitting of the obturator fascia itself.
*   **Contents:** It transmits the [[pudendal nerve]] and the internal pudendal vessels to supply the perineum.

> [!warning] Diagram Alert
> coronal section of the pelvis showing the obturator internus muscle covered by the obturator fascia highlighting the tendinous arch and pudendal canal

### Summary of Obturator Fascia Relationships

| Region | Contiguous Structure / Fascia | Functional Note |
| :--- | :--- | :--- |
| **Medial Surface** | Pelvic cavity / Ischio-anal fossa | Defines the firm lateral boundary of these spaces |
| **Lateral Surface** | Obturator internus muscle | Serves as the medial epimysium of the muscle |
| **Mid-level (Thickening)** | Levator ani muscle | Strong anchor point suspending the pelvic diaphragm |
| **Inferolateral border** | Pudendal canal / Lunate fascia | Protects the neurovascular bundle of the perineum |

### Mnemonic
To remember the key structures intimately related to the lower Obturator Fascia, remember **"O-P-P-P"**:
*   **O**bturator internus covering
*   **P**elvic diaphragm origin (Tendinous arch for levator ani)
*   **P**udendal canal (formed by its splitting)
*   **P**udendal nerve and vessels (contents)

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
