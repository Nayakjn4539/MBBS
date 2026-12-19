---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 981
---

# Ganglion and Synovial Cysts

### Ganglion Cyst

**Definition and Pathogenesis**
A [[ganglion cyst]] is a common, small, benign pseudocyst that arises adjacent to a joint cavity or tendon sheath. It usually develops secondary to myxoid or cystic degeneration of the periarticular connective tissues. 

**Gross Pathology**
*   Presents as a small (usually <1.5 cm), firm, well-circumscribed cystic swelling.
*   **Contents:** Filled with a clear, thick, jelly-like mucinous fluid.
*   **Anatomic Relationship:** It may or may not communicate directly with the adjacent joint cavity or tendon where it is located.

**Microscopic Features**
*   **Wall:** The cyst wall is composed of dense, fibrous, or oedematous connective tissue.
*   **Lining:** Characteristically, it is a *pseudocyst*. It most often has an indistinct lining, lacking a true epithelial cell layer. Occasionally, it may be lined by flattened, discontinuous synovial cells or modified mesenchymal cells.

---

### Synovial Cyst

**Definition and Pathogenesis**
A synovial cyst is a true herniation or outpouching of the synovial membrane through a joint capsule into surrounding soft tissues, or it represents a cystic enlargement of a pre-existing bursa. 
*   **Classic Example:** A Baker's cyst (popliteal cyst) located in the popliteal fossa. It is frequently associated with underlying joint pathologies that cause increased intra-articular pressure and fluid production, such as [[osteoarthritis]] or [[Pathology/Jignotes/Bones, Joints, Soft Tissue Tumours/Rheumatoid Arthritis]].

**Microscopic Features**
*   **Wall & Lining:** Features a true wall lined by a continuous, distinct layer of hyperplastic synovial cells.
*   **Contents:** Contains genuine synovial fluid.
*   **Inflammation:** The wall often exhibits a dense infiltrate of mononuclear chronic inflammatory cells, villous hypertrophy, and fibrin deposition (especially if secondary to rheumatoid arthritis).

---

### Comparison: Ganglion Cyst vs. Synovial Cyst

| Feature | Ganglion Cyst | Synovial Cyst |
| :--- | :--- | :--- |
| **Pathology** | Myxoid degeneration of periarticular tissue | Herniation of the synovial membrane / bursal enlargement |
| **True Cyst Status** | Pseudocyst (Lacks true continuous lining) | True Cyst (Has continuous synovial lining) |
| **Microscopic Lining** | Indistinct or dense connective tissue | True, continuous layer of synovial cells |
| **Contents** | Thick, clear mucinous fluid | Synovial fluid |
| **Joint Communication** | May or may not communicate with joint | Usually communicates directly with the joint cavity |
| **Common Clinical Association** | Often idiopathic, mechanical stress | Osteoarthritis, Rheumatoid arthritis |

> [!warning] Diagram Alert
> Illustration showing the anatomical difference between a ganglion cyst arising from myxoid degeneration adjacent to a tendon sheath, and a synovial cyst (like a Baker's cyst) herniating directly from the joint capsule

---

### Mnemonic for Ganglion Cysts

**GANG**
*   **G**rossly filled with thick mucinous fluid
*   **A**rticular/tendon proximity
*   **N**o true continuous synovial lining (Pseudocyst)
*   **G**anglion cyst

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
