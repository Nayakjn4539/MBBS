---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 970
---

# Osteoarthritis

### Osteoarthritis: Pathologic Features

**Osteoarthritis** is a degenerative joint disease characterized by the progressive deterioration of articular cartilage, secondary remodeling of the underlying subchondral bone, and subsequent inflammatory changes in the synovium. 

> [!warning] Diagram Alert
> Cross-section of a synovial joint affected by osteoarthritis, highlighting areas of cartilage loss, subchondral bone eburnation, microcysts, marginal osteophyte formation, and synovial villous hypertrophy

#### 1. Bone (Subchondral Bone Changes)
Once the overlying articular cartilage is severely damaged or lost, the underlying bone is directly exposed to mechanical stress and undergoes significant pathologic remodeling. 
*   **Eburnation:** The denuded subchondral bone is subjected to immense friction and takes on a smooth, shiny appearance resembling **polished ivory**.
*   **Cellular Death & Resorption:** Mechanical trauma leads to the death of superficial [[osteocytes]].
*   **Microcyst Formation:** Increased osteoclastic activity occurs in the subarticular region, causing focal bone rarefaction, microfractures, and the development of classic microcysts within the subjacent bone. 
*   **Gross Remodeling:** The ongoing damage and reactive bone formation alter the shape of the joint surface, leading to flattening and a characteristic **mushroom-like appearance** of the articular end of the bone.

#### 2. Joint Margins
The peripheral margins of the joint react robustly to the central cartilage damage and altered joint mechanics.
*   **Spur Formation:** The margins respond by producing cartilaginous outgrowths that eventually undergo ossification to form osteophytes (bony spurs).
*   **Joint Lipping:** The progressive accumulation of osteophytes gives the clinical and radiographic appearance of **"lipping"** at the edges of the affected joint.
*   **Loose Bodies:** Over time, these bony outgrowths can loosen, fragment, and detach into the joint space, forming free-floating loose bodies classically referred to as **joint mice**. 

#### 3. Synovium
Unlike rheumatoid arthritis, osteoarthritis is not primarily an inflammatory disease; however, secondary inflammatory changes do occur as the disease progresses.
*   **Early Stage:** Initially, there are absolutely no pathologic changes seen in the synovium.
*   **Advanced Stage:** As cartilage debris and joint mice accumulate, they irritate the synovial lining, leading to a low-grade chronic synovitis accompanied by villous hypertrophy (enlargement of the synovial villi).
*   **Joint Effusion:** A variable amount of synovial effusion may develop as a direct consequence of the chronic synovitis.

---

### Pathologic Summary Table

| Anatomic Structure | Key Pathological Changes in Osteoarthritis |
| :--- | :--- |
| **Subchondral Bone** | Polished ivory appearance (eburnation), microcyst formation, microfractures, flattening and mushroom-like remodeling. |
| **Joint Margins** | Formation of osteophytes (bone spurs), marginal lipping, and shedding of joint mice. |
| **Synovium** | Normal in early stages; late progression to chronic synovitis, villous hypertrophy, and synovial effusion. |

---

### 🧠 **Mnemonic for Osteoarthritis Pathology**
Remember the acronym **BOMBS** to recall the major pathological hallmarks seen in the joints:
*   **B** - **Bone eburnation** (Subchondral bone looks like polished ivory)
*   **O** - **Osteophytes** (Bone spurs causing marginal lipping)
*   **M** - **Microcysts** (and microfractures in the subjacent bone)
*   **B** - **Bodies** (Loose bodies or *joint mice* floating in the joint space)
*   **S** - **Synovitis** (Late-stage chronic inflammation with villous hypertrophy)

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
