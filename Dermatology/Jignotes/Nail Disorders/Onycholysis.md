---
status: pending
tags: []
subject: Dermatology
topic: Nail Disorders
up: 213
---

# Onycholysis

### Definition and Clinical Presentation

Onycholysis is a physical sign defined as the spontaneous separation of the terminal nail plate from the underlying nail bed. 
*   **Progression:** The separation usually begins at the free margin (distally) and progressively advances proximally. Rarely, the separation may primarily involve the lateral borders.
*   **Structural Change:** A distinct space forms at the free edge between the nail plate and the hyponychium. 
*   **Associated Complications:** The newly formed subungual space is prone to trapping moisture, which can lead to secondary colonization by bacteria or fungi. For example, colonization by [[Pseudomonas aeruginosa]] within the onycholytic area characteristically presents as green nails (transverse green stripes or diffuse green discoloration). 

> [!warning] Diagram Alert
> Cross-sectional illustration of a distal digit showing the separation of the nail plate from the underlying nail bed, highlighting the newly formed space above the hyponychium

### Etiology

The etiology of onycholysis is highly variable and multifactorial, ranging from localized dermatoses to systemic internal conditions. 

*Mnemonic to remember the causes of Onycholysis: **T-P-I-N-E-D***
*   **T**rauma / Toxins (Drugs)
*   **P**soriasis / Photo-onycholysis
*   **I**nfections / Idiopathic
*   **N**eoplasms
*   **E**ndocrine (Thyrotoxicosis, Hyperparathyroidism)
*   **D**ermatologic conditions 

| Category | Specific Causes and Associations |
| :--- | :--- |
| **Dermatologic Conditions** | • [[Psoriasis]] (frequently presents with concurrent nail pitting and distal onycholysis)<br>• [[Acute Eczematous Dermatitis\|Eczema]]<br>• Chronic paronychia<br>• Keratosis lichenoides chronica |
| **Infections** | • [[Onychomycosis]] (fungal infection, particularly from agents like *Nattrassia mangiferae* and *Scytalidium hyalinum*; typically presents with nail plate thickening and opacification)<br>• Bacterial infections (e.g., Pseudomonas aeruginosa)<br>• Fungal yeast infections (e.g., [[Candida Albicans\|Candida]]) |
| **Systemic & Internal Diseases** | • [[Thyrotoxicosis]]<br>• [[Hyperparathyroidism]]<br>• Yellow nail syndrome<br>• Erasmus syndrome (systemic sclerosis following exposure to silica) |
| **Medications & Toxins** | • Chemotherapy agents (e.g., taxanes, docetaxel, and capecitabine) causing exudative hyponychial dermatitis with severe exudation<br>• Topical [[5-fluorouracil]] (can cause distal onycholysis if applied to the free edge of the nail)<br>• Drugs inducing photo-onycholysis |
| **Mechanical Factors** | • Repeated mechanical trauma |
| **Malignancies** | • Benign or malignant neoplasms of the nail bed |
| **Unknown** | • Idiopathic (occurs for no known reason) |

### Management and Treatment

The treatment of onycholysis requires a combination of behavioral modifications and targeted pharmacotherapy to allow the nail plate to reattach to the nail bed. 

1.  **Mechanical Debridement:** 
    *   The affected (separated) portion of the nail must be clipped away entirely.
2.  **Environmental Control:** 
    *   **Strict avoidance:** Patients must completely avoid further mechanical trauma and chemical irritants.
    *   **Moisture control:** The nail bed must be kept completely dry. 
    *   *Mechanism:* Clipping the nail and exposing the underlying nail bed promotes drying, which is highly effective in eliminating trapped pathogens such as Pseudomonas aeruginosa and Candida. 
3.  **Medical Therapy:** 
    *   Topical [[Topical and Systemic Corticosteroids|corticosteroids]] are applied to the exposed nail bed to minimize underlying inflammation. 
    *   Decreasing the inflammatory response allows for the eventual reattachment of the newly growing nail.
4.  **Prognosis and Timeline:**
    *   Patience is required; this treatment process typically takes **3 to 6 months or more** for improvement or definitive cure, reflecting the slow growth rate of the nail.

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
