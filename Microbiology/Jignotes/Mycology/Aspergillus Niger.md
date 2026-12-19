---
status: pending
tags: []
subject: Microbiology
topic: Mycology
up: 254
---

# Aspergillus Niger

Aspergillus niger is a common opportunistic fungal pathogen belonging to the genus *[[Aspergillus]]*. It is a ubiquitous filamentous mold found primarily in soil, dust, and decomposing organic matter. While it is a frequent laboratory contaminant, it is also a medically significant organism capable of causing localized and, less commonly, invasive diseases in humans.

---

### **Clinical Manifestations**
Although *[[Aspergillus fumigatus]]* is the most common cause of systemic infections, *Aspergillus niger* is notoriously associated with specific localized infections and toxicoses.

*   **[[Otitis Externa]] (Otomycosis):** *A. niger* is the most common fungal agent causing swimmer's ear or fungal infection of the external auditory canal. It presents with pain, scaling, and a characteristic thick mass of black fungal spores in the ear canal.
*   **[[Aspergillosis|Aspergilloma]] (Fungus Ball):** The organism can colonize pre-existing pulmonary cavities (such as those left by [[tuberculosis]]) to form a solid fungus ball. It does not typically invade lung tissue but can cause severe [[Common Respiratory symptoms#Hemoptysis|hemoptysis]].
*   **Invasive Aspergillosis:** Rare with this species, but can occur in immunocompromised patients (e.g., those with [[neutropenia]], [[leukemia]], or [[AIDS]]). Characterized by the invasion of [[blood vessels]] leading to [[thrombosis]] and [[tissue necrosis]].
*   **Mycotoxicosis:** *A. niger* can contaminate grains and cereals. It is associated with the production of toxins that can act as co-contaminants with aflatoxin or cause nephropathies (e.g., Balkan endemic nephropathy).

---

### **Laboratory Diagnosis**

#### **1. Specimen Collection**
Depending on the clinical presentation, specimens may include:
*   Sputum or bronchoalveolar lavage (BAL) fluid for respiratory issues.
*   Tissue biopsies from invasive lesions.
*   Scrapings or swabs from the ear canal for [[otomycosis]].

#### **2. Direct Microscopy**
Direct visualization of the fungi in clinical specimens provides a rapid presumptive diagnosis.
*   **Potassium hydroxide (KOH) mount:** 10% KOH is used to digest human cells, leaving fungal elements visible. 
*   **Histopathological Stains:** Hematoxylin and eosin (H&E) stain, Periodic acid-Schiff (PAS) stain, and Gomori methenamine silver (GMS) stain.
*   **Microscopic Findings:** Reveals characteristic **narrow septate hyaline hyphae** exhibiting **acute angle branching** (45-degree angle dichotomous branching).

> [!warning] Diagram Alert
> microscopic view showing narrow septate hyaline hyphae with characteristic 45 degree acute angle v shaped branching

#### **3. Fungal Culture**
Culture is essential for species-level identification. Specimens are inoculated onto Sabouraud dextrose agar (SDA) and incubated at 25°C.
*   **Macroscopic Appearance (Colony Morphology):** Rapid growth producing a **black cottony colony** with a **white reverse** side.
*   **Microscopic Appearance (Lactophenol cotton blue mount):** 
    *   Conidiophore arises from a specialized foot cell on the hyphae.
    *   Ends in a **globular-shaped vesicle**.
    *   **Phialides** (sterigmata) are arranged in **two rows** (biseriate).
    *   Black conidia arise from the phialides and cover the **entire vesicle**.

> [!warning] Diagram Alert
> schematic of aspergillus niger showing septate hyphae conidiophore globular vesicle biseriate phialides and radiating chains of black conidia covering the entire vesicle

#### **4. Immunodiagnosis and Biomarkers**
Used primarily for the rapid diagnosis of invasive aspergillosis when culture is too slow or negative.
*   **Galactomannan antigen detection:** An [[Enzyme-Linked Immunosorbent Assay|ELISA test]] detecting galactomannan, a major component of the *Aspergillus* cell wall, in serum or BAL fluid.
*   **Beta-D-glucan assay:** A non-specific marker for invasive fungal infections (positive for *Aspergillus*, *Candida*, and *Pneumocystis*).

---

### **Differentiating Medically Important Aspergillus Species**

| Feature | *Aspergillus niger* | *Aspergillus fumigatus* | *[[Aspergillus flavus]]* |
| :--- | :--- | :--- | :--- |
| **Colony Color** | Black, cottony | Smoky green, velvety | Yellow-green, velvety |
| **Vesicle Shape** | Globular-shaped vesicle | Conical-shaped | Globular-shaped vesicle |
| **Phialides** | Two rows (Biseriate) | Single row (Uniseriate) | One or two rows |
| **Conidia Location** | Covers the entire vesicle | Upper third of the vesicle | Covers the entire vesicle |
| **Conidia Color** | Black conidia | Hyaline | Hyaline |

---

### **Treatment and Management**

*   **Otomycosis:** Treated via careful debridement of the ear canal and topical antifungals (e.g., [[clotrimazole]] drops).
*   **Aspergilloma:** Generally requires surgical excision (lobectomy) if the patient presents with massive hemoptysis. Systemic antifungals have poor penetration into the fungus ball.
*   **Invasive Aspergillosis:** 
    *   **Drug of Choice (DOC):** **[[Voriconazole]]**.
    *   **Alternative Agents:** [[Amphotericin|Liposomal amphotericin B]], [[Posaconazole]], or [[Itraconazole]].
    *   **Salvage Therapy:** [[Echinocandins]] (such as [[Caspofungin]] or [[Micafungin]]) can be used for refractory cases.

---

### **Mnemonics**

To remember the key characteristics of *Aspergillus niger*, remember the word **NIGER**:
*   **N** - **N**arrow septate hyphae (with acute angle branching)
*   **I** - **I**mmunocompromised host (risk for invasive disease)
*   **G** - **G**lobular vesicle 
*   **E** - **E**ar infections (Most common cause of Otomycosis)
*   **R** - **R**ows of phialides (Biseriate / Two rows)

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
