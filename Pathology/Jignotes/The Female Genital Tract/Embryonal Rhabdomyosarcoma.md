---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 794
---

# Embryonal Rhabdomyosarcoma

### Embryonal Rhabdomyosarcoma of the Female Genital Tract

**Definition and Epidemiology**
Embryonal rhabdomyosarcoma is an unusual and highly aggressive [[malignant tumour]] of skeletal muscle origin. When it occurs in the female genital tract, it is classically referred to as sarcoma botryoides. 
*   **Age group:** It predominantly affects female infants and children under 5 years of age.
*   **Location:** The most common and classic location in young girls is the anterior vaginal wall. 
*(Note: Similar tumours can also occur in the [[urinary bladder]], biliary tract, and the head and neck regions such as the orbit, [[nasopharynx]], and [[oral cavity]].)*

> [!warning] Diagram Alert
> Gross appearance of a bulky, polypoid grape-like mass projecting from the vagina, alongside a microscopic view demonstrating the subepithelial cambium layer of tumour cells

---

### Morphologic Features

**Gross Pathology**
*   The tumour classically presents as a bulky, polypoid, **grape-like mass** that fills the vaginal cavity and often projects out of the [[vagina]].
*   The term *botryoides* is derived from the Greek word for a "bunch of grapes". 

**Microscopic Pathology**
The histological presentation of sarcoma botryoides is highly characteristic:
*   **Cambium layer:** A dense, hypercellular band of round to fusiform tumour cells crowds characteristically just underneath the intact vaginal epithelium. 
*   **Myxoid stroma:** The central core of these polypoid, grape-like masses is hypocellular, composed of a loose, edematous myxoid stroma admixed with many inflammatory cells.
*   **Rhabdomyoblast:** The characteristic and diagnostic neoplastic cell is the rhabdomyoblast. These cells have abundant eosinophilic cytoplasm and may exhibit distinctly visible cytoplasmic cross-striations under light microscopy, reflecting their skeletal muscle differentiation.

---

### Diagnostic Markers

**Immunohistochemistry (IHC)** is crucial for confirming the skeletal muscle lineage of the poorly differentiated tumour cells. The tumour cells universally show positive immunohistochemical staining for:
*   **Desmin** (a muscle-specific intermediate filament).
*   **Myogenin** (a skeletal muscle-specific transcription factor).

---

### Clinical Course, Spread, and Treatment

*   **Local Invasion:** The tumour is highly aggressive locally, invading extensively into the pelvis and surrounding structures.
*   **Metastasis:** It frequently metastasises to regional lymph nodes as well as distant visceral sites, most notably the [[Anantomical development of lungs|lungs]] and liver.
*   **Management:** Treatment requires a multidisciplinary approach. Radical surgery combined with systemic chemotherapy offers the best chance of survival and clinical benefit.

---

### Mnemonic for Quick Recall
To remember the key features of Vaginal Embryonal Rhabdomyosarcoma, use the mnemonic **GRAPES**:
*   **G** - **Grape-like** mass (Botryoid appearance)
*   **R** - **Rhabdomyoblast** (Diagnostic cell with cross-striations)
*   **A** - **Anterior vaginal wall** (Classic location)
*   **P** - **Pediatric** age group (< 5 years old)
*   **E** - **Epithelium** has an underlying cellular **cambium layer**
*   **S** - **Stroma** is myxoid / **Skeletal muscle** markers positive (Desmin, Myogenin)

---

### Summary Table

| Feature | Description |
| :--- | :--- |
| **Tumour Type** | Malignant skeletal muscle tumour (Embryonal rhabdomyosarcoma). |
| **Synonym** | Sarcoma botryoides. |
| **Target Population** | Infants and children < 5 years of age. |
| **Primary Site** | Anterior vaginal wall. |
| **Gross Appearance** | Bulky, polypoid, grape-like mass projecting from the vagina. |
| **Microscopic Hallmarks** | Subepithelial cambium layer, central myxoid stroma, rhabdomyoblast with cross-striations. |
| **IHC Markers** | Positive for desmin and myogenin. |
| **Prognosis & Treatment** | Aggressive pelvic invasion; treats with radical surgery and chemotherapy. |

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
