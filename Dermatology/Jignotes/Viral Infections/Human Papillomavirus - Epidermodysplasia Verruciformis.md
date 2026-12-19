---
status: pending
tags: []
subject: Dermatology
topic: Viral Infections
up: 84
---

# Human Papillomavirus - Epidermodysplasia Verruciformis

### Disease Overview and Genetics
Epidermodysplasia verruciformis (EV) is a rare, genetically determined genodermatosis characterized by a unique susceptibility to specific strains of the [[Human Papilloma Virus|human papillomavirus]] (HPV). 

*   **Inheritance Pattern:** Usually an [[autosomal recessive]] trait.
*   **Genetic Defect:** Associated with mutations in the EVER genes (specifically *EVER1* and *EVER2*).
*   **Pathogenesis:** The EVER genes control essential immune responses in the epidermis that regulate HPV replication. In the absence of functional EVER genes, widespread and unchecked replication of EV-specific HPVs occurs. These viruses are actually present in about 35% of the general population in very low copy numbers, but they only become pathogenic in individuals with this specific defect in [[Cell Mediated Immunity]].

### Etiology and Virology
Patients with Epidermodysplasia verruciformis are infected by a distinct group of HPV types, commonly referred to as EV-specific HPVs.

*   **High-Risk Types (Malignant Potential):** HPV-5 and HPV-8. These two types are found in over 90% of the skin cancers that develop in EV patients.
*   **Other Associated Types:** HPV 9, 12, 14, 15, 17, 19 to 25, 36 to 38, 46, 47, 49, and 50.

### Clinical Features
The clinical presentation is extensive and typically begins in childhood. It manifests with two primary morphologies of skin lesions:

1.  **Plane warts (Verruca Plana-like lesions):** Flat, smooth papules that predominantly affect the face, hands, and extremities.
2.  **[[Pityriasis versicolor]]-like macules:** Hypopigmented or erythematous scaly macules and patches that are most frequently distributed on the trunk.

> [!warning] Diagram Alert
> clinical presentation of epidermodysplasia verruciformis showing widespread pityriasis versicolor-like macules on the trunk and plane wart-like lesions on the extremities

### Malignant Transformation
The most severe complication of Epidermodysplasia verruciformis is the high risk of malignant transformation due to the synergistic oncogenic effect of HPV and ultraviolet (UV) light.

*   **Incidence:** Approximately 33% (one-third) of EV patients develop [[squamous cell carcinoma]] (SCC).
*   **Timeline:** SCCs typically develop an average of 24 years after the initial appearance of the benign EV skin lesions, commonly appearing when the patient is between the ages of 20 and 40.
*   **Locations:** Skin cancers most often appear on sun-exposed surfaces.
*   **Precursor Lesions:** Malignancies usually arise on a background of numerous actinic keratoses and lesions of Bowen's disease.
*   **Protective Factors:** Skin cancers are significantly less common in patients with darker skin phototypes (e.g., African patients), highlighting the strong protective effect of epidermal melanin against UV-induced damage.

### Histopathology
The histopathological features of an EV-specific HPV infection are highly characteristic and help differentiate it from ordinary warts.

| Histological Feature | Description |
| :--- | :--- |
| **Cytoplasm** | The cells of the upper epidermis have a characteristic clear, smoky, or light-blue pale cytoplasm. |
| **Nucleus** | Infected cells display a central pyknotic nucleus. |

> [!warning] Diagram Alert
> histopathology of epidermodysplasia verruciformis highlighting cells in the upper epidermis with clear to light-blue pale cytoplasm and central pyknotic nuclei

### Acquired Epidermodysplasia Verruciformis
An acquired form of the disease can occur in severely immunosuppressed patients, most notably those with advanced [[human immunodeficiency virus]] (HIV) infection or [[acquired immunodeficiency syndrome]] (AIDS). 

*   **Clinical Presentation:** Patients develop flat, scaly lesions resembling [[tinea versicolor]]. 
*   **Key Difference from Classic EV:** Unlike the inherited form, progression to squamous cell carcinoma has **not** been reported in patients with acquired EV.

### Management and Treatment
Treatment of Epidermodysplasia verruciformis is challenging and primarily focuses on cancer prevention and surgical management of malignancies.

*   **Strict Sun Protection:** Essential to delay or prevent the synergistic malignant transformation driven by UV radiation and HPV.
*   **Surgical Excision:** The recommended treatment of choice for any developing squamous cell carcinoma.
*   **Skin Grafting:** If grafting is required following tumor excision, the donor grafts must be taken from strictly sun-protected skin (such as the buttocks or inner upper arm) to prevent tumors from arising in the graft tissue.
*   **Contraindications:** **Radiation therapy is strictly contraindicated** in the treatment of EV-related SCCs, as it can induce further aggressive malignant transformation.

> **Mnemonic for Epidermodysplasia Verruciformis (EV):**
> **E.V.I.L. H.P.V.**
> **E** - **E**VER genes mutated
> **V** - **V**ersicolor-like macules (and plane warts)
> **I** - **I**nherited (Autosomal Recessive)
> **L** - **L**ight (UV light) accelerates cancer
> **H** - **H**IV patients can get Acquired EV
> **P** - **P**yknotic nuclei with pale/smoky cytoplasm
> **V** - **V**iruses **5** and **8** cause Squamous Cell Carcinoma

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
