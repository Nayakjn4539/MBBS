---
status: pending
tags: []
subject: Dermatology
topic: Melanocytic Nevi
up: 277
---

# Spitz Nevus

### Clinical Presentation and Architecture
A Spitz nevus is a distinct benign melanocytic neoplasm that can manifest clinically and histologically as a junctional nevus, compound nevus, or intradermal nevus, though the compound nevus is the most common presentation. While often found in children and young adults, their profound resemblance to [[melanoma]] makes their accurate diagnosis critical. 

### Histopathology
The microscopic diagnosis of a Spitz nevus relies on highly specific architectural and cytologic features. A key defining characteristic is its sharp lateral circumscription, which helps differentiate it from malignancies.

*   **Epidermal Changes:** The overlying [[epidermis]] typically shows compact hyperkeratosis, hypergranulosis, and marked pseudoepitheliomatous hyperplasia.
*   **Cytology:** The lesion is composed of large melanocytes with round to spindled nuclei. The epithelioid cells possess large vesicular nuclei, prominent nucleoli, and ample pink cytoplasm. This cytoplasm often has a more amphophilic hue adjacent to the nucleus, yielding a characteristic "two-tone" appearance.
*   **Nesting Pattern:** Nests of cells tend to be oval and are oriented vertically, giving the classic appearance of "raining down" along the adjacent rete ridges. Clefts are characteristically seen adjacent to these nests.
*   **Kamino Bodies:** These are dull-pink globules found within the epidermis representing trapped basement membrane zone material. They are highly characteristic of a Spitz nevus and stain similarly to collagen using a trichrome stain and type IV collagen immunostains.
*   **Base of the Lesion:** The cells characteristically disperse as individual units between collagen bundles at the deep margin of the lesion, which represents benign maturation. 
*   **Vascularity:** Superficial vascular ectasia is commonly observed.

> [!warning] Diagram Alert
> Illustration showing the histologic architecture of a Spitz nevus, highlighting the vertical 'raining down' nests, Kamino bodies at the dermoepidermal junction, and single-cell dispersion at the deep base between collagen bundles.

### Variants of Spitz Nevi
1. **Pigmented Spindle Cell Nevus (Reed Nevus):** Considered a variant of the Spitz nevus, these are typically heavily pigmented macules found on the legs of young women. The cells are smaller and uniformly spindled, but other features parallel classic Spitz nevi. Notably, they stain poorly with S-100A6.
2. **Desmoplastic Spitz Nevus:** Can be compound or intradermal and is characterized by a dense, hypocellular collagenous stroma. They are usually moderately to strongly positive for the p16 marker.
3. **BAP1-mutated nevus (Wiesner nevus):** Composed of dermal nests of large epithelioid melanocytes with pleomorphism and a lack of maturation, mimicking melanoma. Immunoperoxidase staining is uniquely negative for BAP1 and positive for VE1 (the V600E BRAF mutation). These are associated with the familial uveal melanoma syndrome, which concurrently carries a risk for mesothelioma and [[renal cell carcinoma]]. 

### Immunohistochemistry and Molecular Genetics
Adjunctive studies are often required to solidify the diagnosis and rule out a spitzoid melanoma.

*   **S-100A6:** Shows strong and diffuse expression in Spitz nevi, whereas other nevi express it weakly or not at all. Melanomas may express it weakly, but usually patchily or negatively in the junctional component.
*   **HMB-45:** Typically stains Spitz nevi in a top-heavy fashion (staining lost in the deeper aspects due to maturation), while melanoma stains uniformly from top to bottom.
*   **MIB-1 (Ki-67):** A proliferation marker. Positive nuclei are rare in the deep portion of a Spitz nevus, but often numerous throughout a melanoma.
*   **Genetics:** Spitz nevi have a remarkably lower incidence of BRAF mutations and NRAS mutations compared to common acquired nevi. Instead, HRAS mutations are typical, especially in larger lesions with large nuclei. Furthermore, comparative genomic hybridization reveals that a minority of Spitz nevi show an isolated gain of chromosome 11p (the site of HRAS), an aberration not observed in melanoma.

### Differential Diagnosis

| Feature | Spitz Nevus | Melanoma |
| :--- | :--- | :--- |
| **Lateral Border** | Sharply circumscribed | Broad lateral extension; buckshot scatter throughout the epidermis |
| **Deep Margin** | Disperses as single cells between collagen bundles (maturation) | Remains in large nests at the base; minimal maturation |
| **Kamino Bodies** | Commonly present (up to 34%) | Generally absent |
| **Mitoses** | Present, but rare in the deep portion | Frequent deep mitoses |
| **HMB-45 Stain** | Top-heavy staining | Uniform top-to-bottom staining |

### Management and Biopsy Principles
Because of the profound clinical and histological overlap with melanoma, the preferred biopsy technique for a suspected Spitz nevus is complete surgical excision. 

*   Incomplete excisions will fail to capture the deep aspect or the lateral edges, making it impossible to evaluate for sharp lateral circumscription and basal single-cell dispersion (the critical hallmarks of benignity).
*   If a Spitz nevus is incompletely excised, re-excision of the site is broadly recommended to guarantee complete removal. 
*   **Clinical Pearl:** The strict dogma of complete excision must be weighed against patient outcomes. If a typical Spitz nevus extends to the deep margin on the face of a young child, the clinician must balance the risks of anesthesia and cosmetic disfigurement against the likelihood of a malignant process.

***

**Mnemonic to remember the microscopic hallmarks of a Spitz Nevus:**
**SPITZ**
*   **S** - Spindle cells and epithelioid cells
*   **P** - Pseudoepitheliomatous hyperplasia
*   **I** - Individual cells disperse at the base (maturation)
*   **T** - Top-heavy staining with HMB-45
*   **Z** - Z-axis orientation (nests are oriented vertically, "raining down" the rete ridges)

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
