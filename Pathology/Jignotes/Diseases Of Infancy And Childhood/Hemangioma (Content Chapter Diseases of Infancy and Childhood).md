---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Infancy And Childhood
up: 348
---

# Hemangioma (Content Chapter Diseases of Infancy and Childhood)

# [[Hemangioma]] in Infancy and Childhood

### Overview and Incidence
*   [[Vascular Anomalies|Hemangiomas]] are the most common [[Tumors of Nasal Cavity#Benign Tumors|benign tumors]] of infancy.
*   They are extremely common, occurring in approximately 1 in 200 births.
*   While architecturally similar to those occurring in adults, infantile forms often display higher cellularity, a feature that can be deceptively worrisome on microscopic examination.
*   The majority of these lesions are located in the skin, predominantly affecting the face and scalp.

### Clinical Presentation and Natural History
*   Grossly, they produce flat to elevated, irregular, red-blue masses.
*   They classically exhibit a rapid growth phase that conforms to the child's early development.
*   *Spontaneous regression*: Many hemangiomas naturally involute over time. For example, juvenile hemangiomas typically fade between 1 to 3 years of age and undergo complete regression by age 7 in the vast majority of cases.
*   They are usually of primarily cosmetic significance, but certain variants or deeper lesions may produce complications or signal systemic hereditary disorders.

### Major Histologic Variants

| Feature | Capillary Hemangioma | Cavernous Hemangioma |
| :--- | :--- | :--- |
| **Frequency** | Most common type overall | Less common |
| **Location** | Skin, subcutaneous tissue, and mucous membranes | Deep structures, internal organs (e.g., liver, brain) |
| **Microscopy** | Thin-walled capillaries with scant connective tissue stroma | Large, dilated, blood-filled vascular spaces separated by connective tissue |
| **Clinical Course** | Frequently regresses spontaneously (e.g., strawberry birthmark) | Infiltrative; does *not* tend to spontaneously regress |

> [!warning] Diagram Alert
> flowchart showing the clinical course of an infantile capillary hemangioma from rapid growth phase to spontaneous regression over 7 years

### Specific Subtypes & Associated Syndromes

#### Juvenile Hemangioma (Strawberry Hemangioma)
*   A highly common variant of capillary hemangioma occurring in newborn skin.
*   Grows rapidly for the first few months, followed by spontaneous regression in early childhood.

#### Port-Wine Stain
*   Considered by some authorities as a form of [[vascular ectasia]] (nevus flammeus) rather than a true neoplasm.
*   Presents as flat, larger congenital red-blue lesions.
*   Tends to grow with the child and thickens the overlying skin without undergoing spontaneous regression.
*   **Associated Syndrome**: When occurring in the distribution of the [[trigeminal nerve]], a port-wine stain may be a component of Sturge-Weber syndrome (encephalotrigeminal angiomatosis).
*   **Genetics**: The majority of cases are caused by a somatic single-nucleotide missense mutation in the GNAQ gene.

#### Familial and Syndromic Cavernous Hemangiomas
*   **von Hippel-Lindau disease**: An inherited disorder where cavernous hemangiomas can be found in the [[cerebellum]], brain stem, [[retina]], [[pancreas]], and liver.
*   **Familial CNS Cavernous Hemangiomas**: A specific subset of families harbor mutations in one of three specific genes: the KRIT1 gene, CCM2 gene, or PDCD10 gene.

### Mnemonics

To remember the key genes associated with familial CNS cavernous hemangiomas, use the mnemonic **KCP** (Keep Cavernous Pockets):
*   **K** - KRIT1 gene
*   **C** - CCM2 gene
*   **P** - PDCD10 gene

To remember the clinical features of typical infantile hemangiomas, think of **FACES**:
*   **F**ace and scalp are the most common sites.
*   **A**rchitecture resembles adult forms but with higher cellularity.
*   **C**apillary type (strawberry) is most frequent.
*   **E**nlarges initially with child's growth.
*   **S**pontaneous regression usually occurs by age 7.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
