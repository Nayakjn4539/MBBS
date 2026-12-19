---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 976
---

# Mycobacterial Arthritis

# Overview and Etiology

Mycobacterial arthritis, also referred to as tuberculous arthritis or tuberculous osteomyelitis, is a chronic, destructive inflammatory condition of the bone and joint spaces. 

*   **Causative Organism:** Typically caused by [[Mycobacterium tuberculosis]].
*   **Route of Infection:** The infection is almost always secondary to hematogenous dissemination from a primary focus elsewhere in the body (most commonly a [[Tuberculosis#Pulmonary Tuberculosis|pulmonary tuberculosis]] infection).

# Pathogenesis and Clinical Sites

Once the mycobacteria reach the skeletal system via the bloodstream, they induce a profound, chronic granulomatous inflammatory response. 

*   **Joint and Bone Involvement:** The infection frequently involves both the bone and the adjacent joint spaces, leading to severe structural damage.
*   **Spinal Tuberculosis (Pott's disease):** The spine is a highly characteristic and common site for mycobacterial osteomyelitis/arthritis. 
    1.  The infection classically commences in the vertebral body.
    2.  It aggressively spreads to cause the destruction of the intervertebral discs.
    3.  Progressive weakening leads to compression fractures of the vertebrae.
    4.  Severe cases result in permanent neurological damage, most notably paraplegia, due to spinal cord compression.
    5.  **[[Tuberculosis of Spine (Clinical Features and Cold Abscess)#Cold Abscess|Cold abscess]] formation:** Caseous material and pus can extend from the lumbar vertebrae and track along the sheaths of the psoas muscle, forming a fluctuant mass known as a psoas abscess (lumbar cold abscess).

# Morphological and Histopathological Features

### Gross Pathology
*   **Bone Destruction:** The affected tissue appears as a distinct focus of bone and joint destruction. 
*   **Caseous Material:** The normal bone and joint architecture is replaced by soft, friable, cheese-like necrotic material (caseation necrosis).
*   **Sinus Tracts:** The destructive process often forms multiple discharging sinus tracts that burrow through the surrounding soft tissues and rupture through the skin.

### Microscopic Features
The definitive diagnosis relies on identifying the classic hallmarks of mycobacterial infection within the tissue:
*   **Tuberculous granulomas:** The core lesion is a granuloma (tubercle) characterized by a central zone of caseation necrosis.
*   **Cellular Infiltrate:** The necrotic center is surrounded by tuberculous granulation tissue, which is primarily composed of:
    *   **Epithelioid cells:** Modified, elongated macrophages.
    *   **Langhans giant cells:** Large multinucleated giant cells formed by the fusion of macrophages, featuring nuclei characteristically arranged in a horseshoe or necklace pattern at the cell periphery.
    *   A peripheral collar of [[lymphocytes]].
*   **Necrotic bone:** Fragments of dead bone (sequestrum) are often seen interspersed within the granulomatous inflammation.

> [!warning] Diagram Alert
> Microscopic features of a tuberculous granuloma showing central caseous necrosis, surrounding epithelioid cells, Langhans giant cells, and a peripheral rim of lymphocytes

### Special Stains
*   **[[National Tuberculosis Elimination Program|Ziehl-Neelsen stain]] (or AFB stain):** Used to identify the organisms. The mycobacteria appear as bright red, rod-like acid-fast bacilli against a blue background within the necrotic debris or macrophages.

# Pyogenic vs. Mycobacterial (Tuberculous) Arthritis

| Feature | Pyogenic arthritis | Mycobacterial arthritis |
| :--- | :--- | :--- |
| **Onset** | Acute | Chronic, insidious |
| **Primary Inflammatory Cells** | [[Leukocyte Classification#Neutrophils\|Neutrophils]] (Polymorphonuclear cells) | Lymphocytes, [[Macrophages]], Epithelioid cells |
| **Hallmark Lesion** | Suppurative exudate (Pus) | Caseating granulomas |
| **Giant Cells** | Absent | Present (Langhans giant cells) |
| **Special Stains** | Gram stain (Gram-positive or Gram-negative bacteria) | Ziehl-Neelsen stain (Acid-fast bacilli) |

# Complications

1.  **Joint destruction** resulting in severe deformity.
2.  **Pathologic fractures** (especially compression fractures in the spine).
3.  **Paraplegia** secondary to spinal cord compression.
4.  Formation of a **cold abscess** (e.g., psoas abscess).
5.  Chronic discharging **sinus tracts**.

### Helpful Mnemonic
To remember the key features of spinal mycobacterial arthritis, use the mnemonic **P-O-T-T-S**:
*   **P** - Psoas abscess (cold abscess tracking down the muscle)
*   **O** - Infections Of Bone (Granulomatous)
*   **T** - Thoracic and lumbar spine (most common sites)
*   **T** - Tuberculous granulomas with central caseation
*   **S** - Space destruction (involves both the intervertebral disc and joint space)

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
