---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1018
---

# Neurofibromas

Neurofibroma is a common benign nerve sheath tumour of the [[peripheral nervous system]] that arises from a mixture of cell types, primarily [[Leprosy\|Schwann cells]] and [[Scleroderma|fibroblasts]]. They can occur sporadically as isolated lesions or present as multiple tumors in the context of a genetic syndrome. 

#### Clinical Classification and Presentation
Neurofibromas generally present in two distinct clinical patterns:
*   **Solitary Neurofibroma:** Typically presents as a localized, fusiform cutaneous tumor involving a single nerve. It is primarily a tumor of adults and is generally asymptomatic.
*   **Multiple [[Neurofibromatosis]] (von Recklinghausen’s disease):** A hereditary disorder characterized by multiple neurofibromas. Patients classically present with a clinical triad:
    1.  Multiple cutaneous neurofibromas.
    2.  Numerous pigmented skin lesions known as Café au lait spots.
    3.  Pigmented iris hamartomas (Lisch nodules).

> **Mnemonic:** To remember the genetics of [[Neurofibromatosis type 1]] (NF1), count the letters in **"von Recklinghausen"**. There are exactly **17** letters, which corresponds to the affected **Chromosome 17**.

#### Genetics and Pathogenesis
Multiple neurofibromatosis has an autosomal dominant inheritance pattern. 
*   It is linked to a mutation in the neurofibromin 1 gene located on chromosome 17q11.2.
*   Normally, neurofibromin functions as a tumour suppressor gene by inhibiting the p21 RAS oncoprotein.
*   The loss of this inhibitory control over the RAS oncoprotein results in uncontrolled cellular proliferation, manifesting clinically as neurofibromas and Café au lait spots.

#### Morphologic Features

> [!warning] Diagram Alert
> flowchart showing the progression from solitary neurofibroma to plexiform neurofibroma and potential malignant transformation

**Gross Pathology:**
*   A neurofibroma is an unencapsulated, well-demarcated tumor that produces a fusiform enlargement of the affected peripheral nerve. 
*   In von Recklinghausen’s disease, they appear as multiple nodules of varying sizes along small cutaneous nerves or within the visceral branches of sympathetic nerves.
*   The cut surface is typically mucoid and translucent.

**Microscopic Pathology:**
*   The tumor is composed of bundles and interlacing fascicles of delicate, elongated spindle-shaped cells displaying characteristic wavy nuclei.
*   These cellular areas are separated by loose collagen and abundant extracellular mucoid material. This stroma often undergoes mucoid degeneration or myxoid degeneration.
*   Unlike some other nerve sheath tumors, residual nerve fibres (neurites) may be demonstrable within the tumor mass.
*   Histologically, parts of a neurofibroma can closely mimic the loose, acellular Antoni B pattern of a schwannoma, which can cause diagnostic difficulty.

> [!warning] Diagram Alert
> microscopic image of neurofibroma highlighting interlacing bundles of spindle cells with wavy nuclei separated by mucoid matrix

#### Subtypes of Neurofibroma
*   **Plexiform neurofibroma:** This variant involves a major nerve trunk or a group of nerves, occurring as multiple, oval, and irregular swellings along the length of a nerve, causing it to be irregularly expanded. It has a strong association with neurofibromatosis type 1.

#### Immunohistochemistry
To aid in the precise diagnosis of neural tumors, specific immunohistochemical markers are employed:
*   Neurofibromas generally stain positive for epithelial membrane antigen (EMA).
*   They may also show variable positivity for [[Tumour Markers|S-100 protein]], though not as universally or intensely as [[schwannomas]].

#### Clinical Behavior and Complications
*   Neurofibromas have a tendency for local recurrences following surgical excision.
*   **Malignant Transformation:** While solitary lesions rarely turn malignant, sarcomatous transformation into a malignant peripheral nerve sheath tumour (MPNST) is a known complication. 
*   This transformation occurs in approximately 3% of patients with von Recklinghausen’s disease, typically arising from a pre-existing plexiform neurofibroma. 
*   Such malignant tumors display extreme pleomorphism, abundant mitoses, and widespread necrosis.

#### Differential Diagnosis: Neurofibroma vs. Schwannoma

| Feature | Neurofibroma | Schwannoma (Neurilemmoma) |
| :--- | :--- | :--- |
| **Location** | Dermis; along the nerve trunk. | Cerebellopontine angle; extradural sites. |
| **Number** | Solitary, or multiple in neurofibromatosis. | Generally solitary. |
| **Genetics** | Neurofibromatosis type 1 (NF1), chromosome 17, Autosomal dominant. | [[Neurofibromatosis type 2]] (NF2), chromosome 22, Autosomal dominant. |
| **Gross Appearance** | Soft, well demarcated but unencapsulated; cut surface mucoid and translucent. | Firm, encapsulated; cut surface tan and translucent. |
| **Microscopy** | Dense collagen fibres and abundant extracellular mucoid material. | Compact areas (Antoni A) with Verocay bodies, and myxomatous areas (Antoni B). |
| **Relationship to Nerve** | May infiltrate the peripheral nerve. | Encapsulated along the edge of the nerve without invading it. |
| **Immunohistochemistry** | EMA; sometimes S-100 protein. | S-100 protein. |
| **Biological Behavior** | May undergo sarcomatous transformation (turn malignant). | Invariably benign. |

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
