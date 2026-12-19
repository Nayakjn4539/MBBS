---
status: pending
tags: []
subject: Surgery
topic: Special Interventions
up: 491
Date: 2026-03-02
Time: 09:57
video link:
---
### Surgical Interventions in Leprosy (Hansen's Disease)

Surgical intervention in [[leprosy]] is primarily indicated for managing the advanced stages of the disease, addressing functional disabilities, treating acute complications, and correcting cosmetic disfigurements. Surgery is always performed concurrently with systemic anti-leprosy drug treatment and requires a multidisciplinary approach involving plastic surgeons, orthopaedic surgeons, and infectious disease specialists. 

#### 1. Urgent Surgical Interventions
*   **Nerve Abscesses**: Patients may develop abscesses in affected nerves, most commonly the ulnar nerve. These require **urgent surgical decompression** to prevent irreversible nerve damage and permanent sequelae.
*   **Acute Suppuration**: A general surgeon may be required to perform emergency incision and drainage of large abscesses.
*   **Life-Saving [[Amputation]]**: In cases of severe secondary infections, non-salvageable [[gangrene]], or extensive osteolytic destruction where the limb is completely functionless, amputation may be required as a last resort.

#### 2. Reconstructive Surgery for Extremity Deformities
The primary goal in the extremities is to restore functionality that is lost due to peripheral nerve damage caused by [[Mycobacterium leprae]]. 

**Hand Reconstruction**
*   **Pathology**: Involvement of the ulnar nerve and median nerve leads to the classic claw hand deformity and a loss of intrinsic muscle power. 
*   **Surgical Goal**: Return the ability to achieve a functional grasp and pinch grip.
*   **Procedure**: Dynamic [[tendon transfers]] (such as those pioneered by Brand and Tovey) are used to recreate the lost function of the lumbricals. 

**Foot Reconstruction**
*   **Pathology**: Involvement of the common peroneal nerve (lateral popliteal nerve) at the neck of the fibula results in foot drop. The posterior tibial nerve can also be affected, leading to claw toes. 
*   **Surgical Goal**: Restore dorsiflexion and eversion to achieve a normal gait.
*   **Procedure**: The most common reconstructive surgery is the transfer of the tibialis posterior tendon into the dorsum of the foot (e.g., transferring it to the cuboid and cuneiform bones). Specific operations for this include **Ober's procedure** and **Barr's procedure**.

> **Mnemonic for Foot Drop Management in Leprosy: DROP**
> **D**amage to common peroneal nerve.
> **R**esults in foot drop.
> **O**ber's and Barr's procedures are used.
> **P**osterior tibialis tendon transfer.

#### 3. Management of Trophic Ulcers and Bone Lesions
Anaesthesia of the hands and feet makes the patient highly susceptible to unrecognised trauma and secondary bacterial infections. 
*   **Trophic ulcers**: Typically found on the insensate soles of the feet. Treatment includes thorough surgical debridement followed by strict protection and offloading, often using a plaster cast or microcellular rubber (MCR) footwear.
*   **Bone Procedures**: Unresolved deep infections may lead to osteomyelitis or require surgical [[arthrodesis]] (joint fusion) to create a stable, aligned limb.

> [!Warning] Diagram alert: 
> flowchart showing the step-by-step management of a neuropathic foot ulcer in a leprosy patient, from debridement and antibiotics to plaster cast offloading and eventual tendon transfer

#### 4. Craniofacial and Ocular Surgery
*   **Ocular Protection**: Paralysis of the upper branch of the [[facial nerve]] causes [[lagophthalmos]] (inability to close the eyelids). This leads to corneal insensitivity, secondary infection, corneal ulceration, and eventually blindness. Surgical correction (e.g., [[tarsorrhaphy]]) protects the cornea. 
*   **Facial Reconstruction**: Procedures are frequently performed to correct the cosmetic stigma of the disease. This includes reconstruction for a collapsed nasal bridge and the nodular thickening known as leonine facies.

#### 5. Diagnostic Surgical Procedures
*   **Nerve Biopsy**: A sural nerve biopsy is often performed under local anaesthesia to identify nerve abscesses and confirm the diagnosis via Acid-Fast Bacilli (AFB) staining for Hansen's disease.
*   **Skin Biopsy**: Skin smears and biopsies of the advancing edge of a skin lesion or an established leproma can be taken to assess the bacillary load and cellular response.

### Summary of Leprosy Deformities and Surgical Solutions

| Deformity / Complication | Nerve Affected | Surgical Intervention / Management |
| :--- | :--- | :--- |
| **Claw Hand** | Ulnar nerve / Median nerve | Tendon transfers to recreate lumbricals function |
| **Foot Drop** | Common peroneal nerve | Tibialis posterior transfer (Ober's procedure, Barr's procedure) |
| **Lagophthalmos** | Facial nerve (upper branch) | Ocular reconstruction / Tarsorrhaphy to prevent corneal ulceration |
| **Nerve Abscess** | Varies (often Ulnar nerve) | Urgent surgical decompression |
| **Trophic Ulcers** | Sensory nerves (e.g., plantar) | Surgical debridement, plaster cast protection |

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
