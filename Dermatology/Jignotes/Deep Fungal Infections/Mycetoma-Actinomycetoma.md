---
status: pending
tags: []
subject: Dermatology
topic: Deep Fungal Infections
up: 133
---

# Mycetoma-Actinomycetoma

### Mycetoma and Actinomycetoma

[[Mycetoma]] (also known as Madura foot or maduromycosis) is a chronic, suppurative, granulomatous, and inflammatory disease of the skin and subcutaneous tissue that frequently extends to involve the underlying fascia and bone. 

Based on the causative organism, mycetoma is strictly classified into two categories:
*   **Actinomycetoma**: Caused by aerobic, filamentous bacteria (actinomycetes). 
*   **Eumycetoma**: Caused by true fungi.

*Note: While traditionally grouped with deep fungal infections due to clinical similarities, actinomycetoma is essentially a bacterial infection.*

#### Epidemiology and Pathogenesis
*   **Geographic Distribution**: Highly prevalent in the "mycetoma belt", which stretches between latitudes 15° South and 30° North, particularly in arid regions. Endemic countries include Mexico, Venezuela, Argentina, Senegal, Sudan, Somalia, and India.
*   **Demographics**: Men are affected more frequently than women, with a male-to-female ratio ranging from 2:1 to 5:1. It is commonly seen in agricultural workers.
*   **Transmission**: The organisms are ubiquitous in soil and decaying plant matter. They are introduced into the skin and subcutaneous tissues via penetrating trauma (e.g., thorn pricks, splinters, or agricultural injuries). 
*   **Prevalence**: Actinomycetoma is much more common than Eumycetoma, outnumbering it by a ratio of 3:1.

#### Etiological Agents
The pathogens responsible for actinomycetoma are aerobic actinomycetes, primarily from four genera:

*   **[[Nocardia]] species:** *Nocardia brasiliensis*, *Nocardia asteroides*, *Nocardia caviae*, *Nocardia otitidiscaviarum*
*   **Actinomadura species:** *Actinomadura madurae*, *Actinomadura pelletieri*
*   **Streptomyces species:** *Streptomyces somaliensis*, *Streptomyces pelletieri*
*   **Actinomyces species:** *Actinomyces israelii* (a major cause of "lumpy jaw")

> **Mnemonic for Actinomycetoma agents: NASA**
> **N**ocardia, **A**ctinomadura, **S**treptomyces, **A**ctinomyces.

#### Clinical Features
The disease typically begins on the instep or toe webs of the foot, but may involve exposed parts like hands, arms, chest, jaw, and buttocks. Lesions on covered areas are almost always actinomycetoma.

**The Classic Triad of Mycetoma**
1.  **Tumefaction**: A progressive, firm, tumor-like localized swelling.
2.  **Sinus tracts**: Multiple draining sinuses that intermittently open and close.
3.  **Granules (Grains)**: Micro-colonies of the organism discharged from the sinuses in serosanguinous or seropurulent exudate.

*   **Progression**: The lesion begins as a painless, firm subcutaneous nodule that slowly enlarges, softens, and develops draining sinus tracts. Over years, it destroys underlying muscles, tendons, and eventually bones, causing massive deformity and contractures (Madura foot).
*   **Symptoms**: Surprisingly, the lesions are relatively painless and non-tender, explaining why patients frequently present late, often only after significant underlying bone involvement occurs. 

> [!warning] Diagram Alert
> A clinical flowchart differentiating early nodules of mycetoma vs. advanced tumefaction stage demonstrating deep tissue/bone involvement

#### Diagnosis and Investigations
Identification of the causative organism is fundamental as the treatment for actinomycetoma (antibiotics) and eumycetoma (antifungals + surgery) differs completely.

| Investigation | Findings |
| :--- | :--- |
| **Direct Microscopy (KOH Mount / Gram Stain)** | Crush the extracted granules under a coverslip with 10% [[KOH Mount\|potassium hydroxide]] or stain. Actinomycetoma shows thin, Gram-positive filaments (1–2 µm thick) in a Gram-negative amorphous matrix. Eumycetoma shows thicker (2-5 µm) septate hyphae. |
| **Macroscopic Grain Evaluation** | Actinomycetoma typically produces pale, light-colored, cream, or white granules. *Exception: Actinomadura pelletieri produces distinct red granules*. Eumycetoma generally produces dark/black granules. |
| **Culture** | Deep surgical biopsy base is preferred over superficial pus. Use Brain-heart infusion agar (aerobic and anaerobic at 37°C) and Sabouraud dextrose agar (at 37°C and room temperature). |
| **Radiological Imaging** | X-ray determines underlying bone destruction or lytic lesions. [[Magnetic Resonance Imaging#Magnetic Resonance Imaging\|Magnetic resonance imaging]] (MRI) may demonstrate the characteristic "**dot in a circle**" sign representing the grains. |
| **Histopathology** | Features include a suppurative granuloma with foreign body giant cells and neutrophilic microabscesses surrounding the grains. Club formation may be seen at the grain periphery. |

#### Treatment and Management
Fortunately, actinomycetoma is highly responsive to conservative medical therapy, contrasting with eumycetoma which often requires aggressive surgical resection or amputation. 

*   **Standard First-Line Therapy**: [[Sulfonamides]] are the cornerstone. A dosage of 6 to 8 g of [[sulfadiazine]] per day for several weeks is standard.
*   **Combination Therapies**: Given alone or combined with penicillin, tetracycline, [[chloramphenicol]], or [[rifampicin]] to ensure complete cure.
*   **Nocardia brasiliensis**: Highly responsive to diaminodiphenyl sulfone ([[dapsone]]) and sulfonamides.
*   **Welsh regimen**: A highly effective combination therapy consisting of [[Cotrimoxazole]] (Trimethoprim-sulfamethoxazole) and [[Amikacin]]. 
*   **Refractory Cases**: Intravenous [[Imipenem]] is utilized for severe or resistant actinomycetoma.
*   **Surgical Intervention**: Limited surgical debridement may assist medical therapy, but extensive surgery or amputation is typically reserved for extreme, late-stage destruction unresponsive to medicine.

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
