---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 817
---

# Ligamentum Patellae

The **ligamentum patellae** (patellar ligament) is a strong, flat, and thick fibrous band that constitutes the distal, unattached portion of the extensor apparatus of the knee. Morphologically, it is the true tendon of insertion for the [[quadriceps femoris]] muscle, with the patella functioning as a large sesamoid bone embedded within it.

#### Morphological Features
*   **Dimensions:** It is approximately **7.5 cm in length** and **2.5 cm in breadth**.
*   **Continuity:** Its superficial fibers pass completely over the anterior surface of the [[patella]], maintaining direct continuity with the central tendon of the quadriceps femoris.
*   **Extensions:** The medial and lateral expansions of the quadriceps tendon bypass the patella and ligamentum patellae to form the **medial and lateral patellar retinacula**, which reinforce the anterior joint capsule.

#### Attachments
1.  **Superior (Proximal) Attachment:** It is firmly attached to the rough posterior surface and the margins of the apex of the patella.
2.  **Inferior (Distal) Attachment:** It inserts into the smooth, upper portion of the tibial tuberosity. *Note: The attachment is slightly oblique, inserting further distally on the lateral side compared to the medial side.*

#### Anatomical Relations
The ligamentum patellae is intimately related to several friction-reducing bursae and adipose structures:
*   **Superficial:** The distal part of the ligament is separated from the overlying skin by the **subcutaneous infrapatellar bursa**.
*   **Deep:** 
    *   Separated from the synovial membrane of the knee joint by a large mass of adipose tissue known as the **infrapatellar pad of fat**.
    *   Separated from the anterior surface of the upper tibia (just superior to the tibial tuberosity) by the **deep infrapatellar bursa**.

| Feature | Description |
| :--- | :--- |
| **Origin / Superior Attachment** | Apex and rough posterior surface of the patella |
| **Insertion / Inferior Attachment** | Smooth, upper part of the tibial tuberosity |
| **Originating Muscle** | Quadriceps femoris (acts as its distal tendon) |
| **Dimensions** | ~7.5 cm long, 2.5 cm wide |
| **Key Related Bursae** | Subcutaneous infrapatellar bursa (superficial) & Deep infrapatellar bursa (deep) |

#### Clinical Anatomy
*   **Patellar Tendon Reflex (Knee Jerk):** Tapping the ligamentum patellae with a reflex hammer elicits a sudden, involuntary extension of the knee joint. This is a monosynaptic stretch reflex used clinically to test the integrity of the **L3 and L4 spinal segments** (primarily mediated by the femoral nerve).
*   **Surgical Grafting:** The middle one-third of the patellar ligament, often harvested with bone blocks from the patella and tibial tuberosity (bone-patellar tendon-bone graft), is frequently utilized for the surgical reconstruction of a ruptured [[anterior cruciate ligament]] (ACL).
*   **Avulsion Injuries:** Sudden, violent contraction of the quadriceps muscle (e.g., during jumping or stumbling) can cause the ligamentum patellae to avulse the tibial tuberosity, especially in adolescents where the secondary ossification center has not fully fused.
*   **Clergyman's Knee:** Repetitive friction or pressure over the lower part of the ligamentum patellae can lead to inflammation of the subcutaneous infrapatellar bursa, a condition historically termed "clergyman's knee" due to prolonged kneeling.

> [!warning] Diagram Alert
> sagittal section of the knee joint showing the attachments of the ligamentum patellae to the patella and tibial tuberosity, alongside the infrapatellar fat pad and associated bursae

> **Mnemonic:** To remember the layers related to the ligament from superficial to deep at the knee, use: **"Some Students Love Deep Fat"**
> *   **S**kin
> *   **S**ubcutaneous infrapatellar bursa
> *   **L**igamentum patellae
> *   **D**eep infrapatellar bursa
> *   **F**at pad (infrapatellar)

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
