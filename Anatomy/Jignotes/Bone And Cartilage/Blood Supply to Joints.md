---
status: pending
tags: []
subject: Anatomy
topic: Bone And Cartilage
up: 25
---

# Blood Supply to Joints

### Blood Supply of Synovial Joints

The vascularization of [[synovial joints]] is a highly specialized system designed to nourish the joint structures while maintaining the integrity of areas subjected to high mechanical stress. 

#### Arterial Supply
The arterial blood supply to a joint originates from the major arteries that cross it. These arteries give off articular and epiphyseal branches that form an intricate network around and within the joint.

*   **Periarticular Arterial Plexus**: Neighboring arteries surrounding the joint give off branches that anastomose to form this extensive outer network.
*   **Subsynovial Vascular Plexus**: Numerous vessels from the periarticular plexus pierce the fibrous capsule to form a rich vascular network located in the deeper layers of the synovial membrane.
*   **Circulus Vasculosus (Circulus Articularis Vasculosus)**: The blood vessels within the synovial membrane terminate at the margins of the articular surfaces in a specialized fringe of looped anastomoses known as the circulus vasculosus. 

**Tissues Supplied by the Arterial Network:**
The rich vascular plexuses provide direct blood supply to the:
*   Joint capsule
*   Synovial membrane
*   Epiphysis of the articulating bones

**Post-Epiphyseal Fusion Changes:**
After the fusion of the epiphyseal plate, vascular communications are established between the circulus vasculosus and the end arteries of the [[metaphysis]]. This newly formed anastomosis is clinically significant as it minimizes the chances of osteomyelitis localizing in the metaphysis of mature bones.

#### Avascular Joint Structures
Certain internal joint structures are completely devoid of blood vessels and rely entirely on diffusion from the surrounding synovial fluid for their nutrition. 

*   **Structures Lacking Blood Supply**:
    *   Articular cartilage
    *   Intra-articular menisci
    *   Cartilaginous discs
*   **Physiological Basis for Avascularity**: 
    1.  **Mechanical Compression**: These deformable tissues are subjected to immense mechanical pressures during joint movement, which would physically collapse any hollow blood vessels located within them.
    2.  **Chemical Inhibition**: High concentrations of proteoglycans in these cartilaginous tissues act as a natural inhibitor of vascular growth (angiogenesis), actively excluding blood vessels from entering the matrix.

#### Lymphatic Drainage
The lymphatic drainage of a joint mirrors its vascular supply and provides a crucial transport pathway for immune surveillance and fluid balance.
*   A dense lymphatic plexus is located in the subintima of the synovial membrane.
*   These lymphatic vessels drain outwards along the corresponding blood vessels to ultimately empty into the regional deep lymph nodes.

> [!warning] Diagram Alert
> anatomical cross-section of a synovial joint showing the periarticular arterial plexus, penetrating vessels through the fibrous capsule, the circulus vasculosus at the articular margins, and the avascular articular cartilage

### Quick Review Table: Joint Vascularization

| Joint Structure | Vascularity Status | Source of Nutrition |
| :--- | :--- | :--- |
| **Fibrous Capsule** | Highly Vascular | Periarticular arterial plexus |
| **Synovial Membrane** | Highly Vascular | Subsynovial vascular plexus & Circulus vasculosus |
| **Articular Cartilage** | Avascular | Diffusion from synovial fluid |
| **Intra-articular Menisci** | Avascular | Diffusion from synovial fluid |
| **Epiphysis** | Vascular | Circulus vasculosus |

**Mnemonic for Synovial Joint Blood Flow:**
Remember **"P-A-C-man"** eats the joint vessels:
**P**eriarticular plexus (Outer)
**A**rticular capsule (Pierced by vessels)
**C**irculus vasculosus (Inner margin anastomoses)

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
