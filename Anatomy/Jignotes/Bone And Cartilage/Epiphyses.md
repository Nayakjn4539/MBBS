---
status: pending
tags: []
subject: Anatomy
topic: Bone And Cartilage
up: 14
---

# Epiphyses

### Epiphyses of Bone

The epiphyses (singular: epiphysis) are the expanded ends and tips of a developing [[long bone]] which ossify from one or more secondary centers of ossification. 

#### Gross Structure and Histology
*   **Architecture:** The epiphysis is primarily composed of a meshwork of bony plates known as spongy bone (or [[cancellous bone]]) containing red bone marrow, enclosed by a thin outer shell of [[compact bone]]. 
*   **Articular Surface:** The portions of the epiphyses that form joints are devoid of [[periosteum]] and are instead covered by a smooth layer of [[hyaline cartilage]] called the articular cartilage.
*   **Relationship to the Shaft:** During the growth phase, the epiphysis is separated from the diaphysis (shaft) and [[metaphysis]] by a cartilaginous plate known as the epiphyseal plate or growth plate. 

> [!warning] Diagram Alert
> Diagram of a young long bone showing the diaphysis, metaphysis, epiphyseal plate of cartilage, and epiphysis

#### Classification of Epiphyses
Based on their function, evolution, and typical presence, epiphyses are classified into four distinct types.

**Mnemonic to remember types of epiphyses:** **PATA**
*   **P**ressure epiphysis
*   **A**berrant epiphysis
*   **T**raction epiphysis
*   **A**tavistic epiphysis

| Type of Epiphysis | Description and Characteristics | Classic Examples |
| :--- | :--- | :--- |
| **Pressure epiphysis** | These are articular and take a direct part in the transmission of body weight. They protect the growing epiphyseal cartilage from excessive compressive forces. | Head of the femur; lower end of the radius. |
| **Traction epiphysis** | These are nonarticular and do not participate in weight transmission. They provide attachment points for tendons, which exert traction (pull) on the epiphysis. They usually ossify later than pressure epiphyses. | Greater and lesser trochanters of the femur; greater and lesser tubercles of the humerus. |
| **Atavistic epiphysis** | These are phylogenetically independent bones in lower animals that have become fused to another bone in humans. | Coracoid process of the scapula; os trigonum (lateral tubercle of the talus). |
| **Aberrant epiphysis** | These are supernumerary or developmental anomalies that are not always present. | Epiphysis at the head of the first metacarpal; epiphysis at the base of the other metacarpal bones. |

> [!warning] Diagram Alert
> Types of epiphyses showing pressure, traction, atavistic, and aberrant examples on various human long bones

#### Ossification and Epiphyseal Fusion
*   **Appearance:** Epiphyses develop from secondary centers of ossification typically after birth, appearing within the cartilaginous ends of the bone. 
*   **Growth:** They enlarge as endochondral ossification progresses until the ends of the bone become almost entirely bony, leaving only the epiphyseal plate and the articular cartilage.
*   **Fusion:** When a bone attains its full length, the chondrocytes in the epiphyseal cartilage stop proliferating. Ossification continues to extend until the entire epiphyseal plate is converted into bone. 
*   **Epiphyseal Scar:** The merging of the diaphyseal and epiphyseal bone is termed **fusion of epiphysis**. Remnants of the calcified cartilage coated by bone may persist radiographically as an epiphyseal scar or epiphyseal line.

#### Blood Supply
*   **Epiphyseal arteries:** The epiphyses receive their blood supply from the epiphyseal arteries, which are derived from the periarticular vascular arcades (known as the circulus vasculosus) located on the nonarticular bony surfaces. 
*   **Foramina:** Out of numerous vascular foramina in the epiphyseal region, only a select few admit the epiphyseal arteries, while the rest serve as venous exits.
*   **Vascular Isolation:** Before epiphyseal fusion, the epiphyseal blood supply is largely isolated from the metaphyseal blood supply by the cartilaginous epiphyseal plate. Upon fusion, vascular communications are established between the epiphyseal and metaphyseal arteries.

#### Clinical Anatomy
*   **Osteomyelitis and [[Septic Arthritis]]:** The relationship between the capsular attachment of a joint and the epiphyseal line is clinically crucial. If the epiphyseal line and the highly vascular metaphysis are located entirely *within* the joint capsule (intracapsular), infections of the bone (osteomyelitis) can easily spread into the joint cavity, resulting in septic arthritis.
*   **Skeletal Age:** The predictable chronological appearance and fusion of various secondary centers of ossification are highly valuable in medicolegal and anthropological contexts for determining the skeletal age of an individual.
*   **[[Achondroplasia]]:** A genetic defect in endochondral ossification at the epiphyseal cartilage leads to insufficient and disorderly bone formation, stunting the longitudinal growth of long bones and resulting in dwarfism.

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
