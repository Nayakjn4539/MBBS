---
status: pending
tags: []
subject: Anatomy
topic: General Anatomy
up: 2
---
# Nail

### Nails (Onycho / Ungues)

**Synonyms:** *Onych* or *Onycho* (Greek), *Ungues* (Latin).

Nails are hardened, keratin plates (cornified zones) situated on the dorsal surface of the tips of fingers and toes. They act as a rigid support for the digital pads of the terminal phalanges, providing protection and aiding in fine prehension. 

#### Structure and Parts of the Nail Apparatus

The nail apparatus consists of multiple integrated structures that anchor the nail and facilitate its growth. 

> [!warning] Diagram Alert
> Sagittal and dorsal view of a distal phalanx illustrating the parts of the nail apparatus including the nail plate, nail matrix, lunula, eponychium, and hyponychium

| Structure | Anatomical Description |
| :--- | :--- |
| **Root** (Radix) | The proximal hidden part of the nail that is buried into the nail groove and overlapped by the proximal nail fold. |
| **Free border** | The distal unattached portion of the nail that extends beyond the skin. |
| **Nail plate** (Body) | The exposed, translucent part of the nail adherent to the underlying tissue. It is formed by nonnucleated cornified cells (corneocytes) packed with hard keratin. |
| **Nail bed** | A highly vascular connective tissue layer beneath the nail plate. It is a direct continuation of the stratum basale and stratum spinosum of the epidermis. Its rich vascularity accounts for the pink color of the healthy nail. |
| **Nail matrix** (Germinal matrix) | The thickened germinative zone located at the root of the nail. Cellular proliferation here is directly responsible for forming the nail plate and ensuring continuous nail growth. |
| **Lunule** (Lunula) | The proximal, soft, half-moon-shaped white opacity of the nail plate that overlies the germinal matrix. |
| **Eponychium** (Cuticle) | An extension of the stratum corneum from the proximal nail fold that overlaps and protects the base of the nail plate. |
| **Hyponychium** | The thickened portion of the stratum corneum that lies immediately under the free edge of the nail plate. |
| **Lateral nail folds** (Nail wall) | Epidermal folds that overlap the lateral sides of the nail. The spaces between these folds and the plate are the lateral nail grooves. |
| **Perionychium** | A collective term that includes the nail wall and the cuticle area. |

#### Development and Growth

*   **Embryological Origin:** Nails develop exclusively from the surface ectoderm.
*   **Morphogenesis:** At the 10th week of intrauterine life, the ectoderm at the tip of each digit thickens to form a primary nail field. This thickening subsequently migrates dorsally and becomes surrounded by U-shaped nail folds.
*   **Mechanism of Growth:** Nail growth is a continuous process driven by the proliferation of cells within the nail matrix. 
*   **Composition:** The nail plate is composed of hard keratin that, unlike the stratum corneum of normal skin, does not desquamate. The extreme hardness of the nail is attributed to the high sulfur content of its keratin.
*   **Growth Rate:** The growth of fingernails is notably faster than that of toenails.

> **Mnemonic for Nail Layers (Superficial to Deep):**
> **P**lease **B**e **M**y **H**ero
> **P**late (Nail plate)
> **B**ed (Nail bed)
> **M**atrix (Nail matrix - proximal deep)
> **H**yponychium (distal deep)

#### Clinical Anatomy and Pathologies of the Nail

The clinical appearance of the nails often serves as a window into systemic health.

| Clinical Condition | Anatomical/Pathological Basis |
| :--- | :--- |
| **Pale nails** | A classic clinical sign seen in anaemia due to reduced hemoglobin in the highly vascular nail bed. |
| **Koilonychia** | Thin, brittle, and spoon-shaped nails. This is a hallmark sign of iron deficiency anaemia or [[vitamin B12 deficiency]]. |
| **Nail clubbing** | Bulbous swelling of the nail bed leading to convex curved nails and an increased angle between the cuticle and the nail plate. Often occurs in chronic suppurative diseases (e.g., [[lung abscess]], [[bronchiectasis]], osteomyelitis) and severe forms of cyanosis (e.g., Fallot's tetralogy, chronic [[congestive cardiac failure]]). |
| **Paronychia** | A common bacterial or fungal infection targeting the base of the nail and surrounding tissue. |
| **Onychia** | Severe inflammation of the nail folds that results in pus formation and can lead to the shedding of the nail. |
| **[[Onycholysis]]** | Also known as ingrown nails (*unguis incarnates*). A painful condition involving the separation of the nail plate from the nail bed or injury caused by an ingrowing plate. |
| **Onychodystrophy** | Generalized deformation or malformation of the nail structure. |
| **Onychogryposis** | Severe hypertrophy of the nail that produces a thick, curved, "ram's horn" appearance. |
| **[[Onychomycosis]]** | Fungal infection of the nail apparatus, commonly affecting toenails. |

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
