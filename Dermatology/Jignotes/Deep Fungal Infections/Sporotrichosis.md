---
status: pending
tags: []
subject: Dermatology
topic: Deep Fungal Infections
up: 129
---

# Sporotrichosis

### Overview and Etiology

Sporotrichosis, classically referred to as **Rose gardener's disease**, is a chronic, subcutaneous lymphatic mycosis caused by the dimorphous fungus **Sporothrix schenckii**. 

*   **Habitat:** The fungus naturally grows on decaying vegetable matter, soil, wood, and timbers in underground mines.
*   **Epidemiology:** It occurs in both tropical and temperate climates but is notably more active in humid environments with temperatures between 16°C and 20°C. 
*   **At-Risk Populations:** It is largely an occupational hazard for farmers, laborers, horticulturists, and miners. 

### Pathogenesis and Transmission

*   **Traumatic Inoculation:** The fungus is primarily introduced into the human body through minor trauma, such as thorn pricks or splinter injuries.
*   **Zoonotic Transmission:** Rarely, Sporothrix schenckii can be transmitted to humans via a cat scratch. 
*   **Incubation Period:** Lesions typically appear 8 to 30 days following initial inoculation. 

### Clinical Features

The disease most commonly affects the extremities and classically evolves through a distinct chronological pattern:

1.  **Primary Lesion:** Begins as a painless, asymptomatic, indurated nodule or papule at the site of inoculation. It gradually enlarges and often ulcerates, forming a nodulo-ulcerative lesion.
2.  **Lymphatic Spread:** The hallmark clinical sign is the development of **nodular lymphangitis**. Following the appearance of the primary nodule, secondary suppurative nodules arise in a linear pattern along the draining lymphatic channels of the affected limb.
3.  **Regional Lymphadenopathy:** Lymphadenopathy is a frequent accompaniment as the infection tracks proximally.
4.  **Other Variants:** 
    *   **Fixed cutaneous sporotrichosis:** The infection remains localized to the inoculation site without lymphatic spread.
    *   **Disseminated sporotrichosis:** Extracutaneous or widespread systemic dissemination is rare but can occur, particularly in immunocompromised patients.

> [!warning] Diagram Alert
> flowchart showing the progression of sporotrichosis from initial thorn prick to primary local nodule to subsequent lymphatic spread

### Differential Diagnosis

The classical presentation of a linear chain of nodules along the lymphatics (sporotrichoid spread) requires careful differentiation from other infectious causes. 

**Mnemonic to remember Nodular Lymphangitis causes:**
*Think of the phrase: **S**ome **M**icrobes **N**ever **L**eave **T**he **L**ymphatics!*
*   **S** - Sporotrichosis
*   **M** - *Mycobacterium marinum* 
*   **N** - [[Nocardiosis]]
*   **L** - [[Leishmaniasis]] (Cutaneous)
*   **T** - [[Tularemia]]

| Disease | Distinguishing Clinical Features |
| :--- | :--- |
| **Atypical mycobacterial infection** (*Mycobacterium marinum*) | Often known as "swimming pool/fish tank granuloma"; history of occupational exposure to marine life or contaminated water. |
| **Nocardiosis** | Often presents with severe suppuration and distinct histological granules. |
| **[[Cutaneous leishmaniasis]]** | History of sandfly bites in endemic regions; typically presents as an edematous nodule that ulcerates, though lymphatic spread can occur. |
| **Tularemia** | Highly infectious; usually accompanied by systemic constitutional symptoms and severe regional lymphadenopathy. History of contact with rabbits or tick bites. |

### Investigations and Diagnosis

The diagnosis is primarily clinical, supported by chronicity, the characteristic chain of lesions, and a benign systemic nature, but must be confirmed via laboratory investigations.

*   **Fungal Culture (Gold Standard):** Cultured on **Sabouraud's dextrose agar**. Initially displays moist, white colonies with a wrinkled surface, which gradually darken to a brown or black color over time.
*   **Histopathology:** Routine hematoxylin and eosin (H&E) staining is often unhelpful for directly visualizing the fungus, but typically shows minute intraepidermal abscesses within a hyperplastic epidermis, alongside a mixed dermal infiltrate containing neutrophils, lymphocytes, plasma cells, and small granulomas. 
*   **Special Pathological Findings:** 
    *   **Asteroid body:** A central basophilic yeast surrounded by radiating, eosinophilic material (the Splendore-Hoeppli phenomenon) may be seen in tissue sections.
*   **Immunofluorescence:** Direct immunofluorescent antibodies technique is highly effective in identifying *Sporothrix schenckii* in tissue sections.
*   **Sporotrichin test:** A skin test that is usually positive in infected individuals.

### Treatment and Management

Management options range from systemic antifungals to physical therapies depending on the disease extent.

#### Pharmacological Therapy
*   **[[Itraconazole]]:** The drug of choice (DOC) for cutaneous and lymphocutaneous sporotrichosis. *S. schenckii* is highly sensitive to it. In immunocompetent hosts, it is continued for 1 to 2 months after clinical resolution (usually a total of 3-6 months of therapy).
*   **Potassium iodide:** A traditional and highly effective treatment. Administered as an aqueous saturated solution of potassium iodide (SSKI). The dose starts at 1 mL thrice daily in milk or water, gradually increased to 3 to 4 mL thrice daily, and continued for 3 to 4 weeks after apparent clinical recovery.
*   **[[Terbinafine]]:** (250 mg/day) represents an effective and safe alternative treatment for cutaneous sporotrichosis.
*   **[[Amphotericin B]]:** Reserved for severe, disseminated, or deep articular cases. Given as a lipid formulation (3–5 mg/kg daily), followed by long-term maintenance with oral itraconazole (200 mg twice daily for at least 1 year or lifelong in immunocompromised patients).

#### Adjunctive/Supportive Therapy
*   **Thermotherapy:** *Sporothrix schenckii* is intolerant to temperatures above 38.5°C (101°F). The application of local hot compresses, hot packs, or a heating pad to the affected area twice a day is a highly useful adjunct to pharmacological treatment.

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
