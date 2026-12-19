---
status: pending
tags: []
subject: Dermatology
topic: Histiocytoses
up: 303
---

# Juvenile Xanthogranuloma

### Juvenile Xanthogranuloma (JXG)

Juvenile xanthogranuloma is the most common form of non-Langerhans cell histiocytosis (Non-LCH). It represents a benign, often self-healing proliferation of dermal dendrocytes rather than Langerhans cells. 

#### Clinical Features
*   **Cutaneous Lesions:** Typically presents as solitary or multiple, well-demarcated, firm, yellow-to-red-brown papules, nodules, or plaques. 
*   **Key Distinguishing Feature:** Unlike [[Langerhans cell histiocytosis]] (LCH), there is a characteristic lack of crusting or scaling over the lesions. 
*   **Extracutaneous Involvement:** While primarily a skin condition, it can involve internal organs. 
    *   **Ocular Involvement:** Mass lesions of the nasal region, orbital region, and [[paranasal sinuses]] can occur, sometimes causing erosion into the orbit and extending to the skull.
    *   **Systemic JXG:** Other extracutaneous sites (in order of frequency) include the [[Anantomical development of lungs|lungs]] (respiratory distress, nodular opacities), liver (hepatomegaly, fatal giant cell hepatitis), testes (mass), and rarely the [[central nervous system]] (CNS), kidneys, [[spleen]], and retroperitoneum.

> [!warning] Diagram Alert
> Clinical photograph of a child showing multiple yellow-brown, dome-shaped papules of Juvenile Xanthogranuloma on the head and neck region

#### Important Syndromic Associations
Evaluating a child with juvenile xanthogranuloma requires a careful physical examination for specific concurrent conditions.
*   **The "Triple Association":** The concurrent presence of JXG and [[neurofibromatosis type 1]] (NF-1) increases the risk of developing juvenile myelomonocytic leukemia (JMML). Patients with NF-1 and JXG have been reported to be 20 to 32 times more likely to develop JMML. 
    *   *Clinical Pearl:* The presence of nevus anemicus in a young infant with JXG should put the clinician on high alert for underlying NF-1. 
*   **Other Associations:** Childhood JXG may also be associated with [[mastocytosis]], childhood acute lymphoblastic leukemia (ALL), and [[Wiskott-Aldrich syndrome]].

> **Mnemonic for JXG Associations:**
> **J**uvenile **X**anthogranuloma **N**eeds **J**MML **M**onitoring! 
> (**J**XG + **N**F-1 = **J**MML + **M**astocytosis)

#### Histopathology
The biopsy features vary depending on the evolutionary stage of the lesion:
*   **Architecture:** Nonencapsulated but well-circumscribed cellular proliferations in the upper and middle reticular dermis. It may extend into the subcutaneous tissue but usually abuts the epidermis with no grenz zone. 
*   **Epidermotropism:** Conspicuously absent.
*   **Early Lesions:** Composed primarily of mononuclear cells with abundant amphophilic cytoplasm that is not yet heavily lipidized or vacuolated.
*   **Mature Lesions:** Cells become vacuolated and highly lipidized (foam cells). Characteristic Touton giant cells (multinucleated foam cells with a wreath-like arrangement of nuclei) and foreign body giant cells appear.
*   **Inflammatory Infiltrate:** A mix of [[lymphocytes]], [[Neutrophil Structure and Function|eosinophils]], and [[Leukocyte Classification#Neutrophils|neutrophils]]. Notably, it lacks plasma cells. 
*   **Late/Old Lesions:** Fibrosis eventually replaces the cellular infiltrate. 
*   *Note:* Rarely, psammoma bodies may be found in the lesion.

> [!warning] Diagram Alert
> Histological slide (H&E stain) highlighting Touton giant cells—large multinucleated cells with a central ring of nuclei surrounded by peripheral foamy/lipidized cytoplasm

#### Immunohistochemistry (IHC)
IHC is crucial in confirming extracutaneous JXG and distinguishing JXG from LCH.
*   **Positive Markers:** Factor XIIIa, vimentin, fascin, MS-1, and CD68.
*   **Negative Markers:** CD1a and [[Tumour Markers|S-100]] (which are strictly specific for Langerhans cells). *Note: A rare few S-100 positive cells may occasionally be seen, but it is overwhelmingly negative.*

> **Mnemonic for JXG Immunomarkers:**
> **F**oamy **M**acrophages **V**ery **C**learly **F**orm JXG
> (**F**actor XIIIa, **M**S-1, **V**imentin, **C**D68, **F**ascin)

#### Differential Diagnosis

| Disease | Clinical Features | Histological / IHC Clues |
| :--- | :--- | :--- |
| **Juvenile Xanthogranuloma** | Yellow/red-brown papules, uniform size, no scale. | Touton giant cells, Negative for CD1a & S-100. |
| **Langerhans Cell Histiocytosis** | Seborrheic distribution, purpuric, crusting and scaling. | Positive for CD1a & S-100, [[Langerhans Cell Histiocytosis\|Birbeck granules]] on EM. |
| **[[Spitz Nevus]]** | Solitary pink/red papule in a child. | Melanocytic proliferation, requires biopsy to rule out. |
| **[[Benign Cephalic Histiocytosis]]** | Flat lesions primarily on head/neck. | Lacks prominent lipidization/Touton cells early on. |
| **Mastocytosis** | Urticates when scratched (Darier's sign). | Mast cell infiltrates, positive for CD117/Tryptase. |

#### Treatment and Management
*   **Cutaneous Lesions:** Reassurance and observation. The vast majority of skin and extracutaneous lesions spontaneously regress and do not recur, even if incompletely excised.
*   **Disseminated/Systemic JXG:** In rare cases where the visceral burden (e.g., progressive CNS, liver, or bone marrow involvement) threatens the patient's life, aggressive therapy is mandated. These cases are managed using similar chemotherapy protocols to those used for severe Langerhans cell histiocytosis (LCH).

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
