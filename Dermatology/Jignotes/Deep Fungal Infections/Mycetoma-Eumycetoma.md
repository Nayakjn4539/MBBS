---
status: pending
tags: []
subject: Dermatology
topic: Deep Fungal Infections
up: 132
---

# Mycetoma-Eumycetoma

### Eumycetoma (True Fungal Mycetoma)

**[[Mycetoma|Eumycetoma]]** (also known as **Madura foot** or **maduromycosis**) is a chronic, localized, slowly progressive, granulomatous subcutaneous infection caused by true fungi. It is characterized by severe localized tissue swelling and the formation of sinus tracts that discharge distinct granules. 

#### Epidemiology and Transmission
*   **Geographic Distribution:** Most prevalent in the **mycetoma belt**, which stretches between the latitudes of 15° South and 30° North in relatively arid tropical and subtropical regions (e.g., Mexico, Venezuela, Senegal, Sudan, Somalia, India).
*   **Demographics:** Men are affected far more frequently than women (male-to-female ratio ranges from 2:1 to 5:1).
*   **Occupational Hazard:** Highly associated with agricultural workers, farmers, and barefoot laborers.
*   **Mode of Transmission:** Direct traumatic inoculation of the pathogenic fungi from soil or decaying plant material into the skin, typically via a penetrating injury like a thorn prick or splinter. 

#### Etiology
Eumycetoma is caused by true fungi (eumycetes), which are broadly divided based on the pigmentation of the hyphae and the color of the grains they produce.

| Classification | Organism Characteristics | Common Causative Agents |
| :--- | :--- | :--- |
| **Dematiaceous fungi** | Produce brown or black grains due to melanin in their cell walls. | *Madurella mycetomatis*, *Madurella grisea*, *Exophiala jeanselmei*, *Leptosphaeria senegalensis*, *Phialophora verrucosa*, *Curvularia lunata* |
| **Hyaline fungi** | Produce white, yellow, or pale grains. | *Pseudallescheria boydii* (anamorph: *Scedosporium apiospermum*), *Acremonium falciforme*, *Fusarium moniliforme*, *Aspergillus nidulans* |

*Note: Actinomycetoma (caused by filamentous bacteria) is 3 times more common than eumycetoma globally.*

#### Clinical Features
The disease progresses slowly and insidiously over months to years. The lower extremities are the most frequently involved sites (especially the instep or toe webs), but lesions can also appear on the hands, arms, chest, jaw, and buttocks.

**The Classic Clinical Triad (Mnemonic: TSG - The Swollen Grains):**
1.  **T - Tumefaction:** A painless, non-tender, firm nodule that slowly progresses into a massive, indurated, and deformed subcutaneous swelling.
2.  **S - Sinus tracts:** Multiple draining [[fistulas]] develop on the surface of the indurated mass. 
3.  **G - Granules (Grains):** The sinus tracts intermittently discharge a serosanguinous or seropurulent fluid containing characteristic fungal colonies visible to the naked eye.

*   **Advanced Disease:** The infection spreads locally along fascial planes. Unlike some other infections, it readily invades the underlying fascia, muscle, and bone. Regional lymphadenopathy is uncommon unless there is a secondary bacterial infection.

> [!warning] Diagram Alert
> Clinical triad of Mycetoma showing a massively swollen foot with multiple draining sinus tracts and discharging visible granules

#### Diagnosis and Investigations
Prompt and accurate diagnosis is critical to differentiate eumycetoma from actinomycetoma, as their treatments are radically different. 

*   **Potassium hydroxide (KOH) mount:** 
    *   Examination of crushed grains from deep sinuses using 10-20% KOH. 
    *   **Diagnostic finding:** Thick, septate fungal hyphae measuring 2–5 µm in diameter (distinguishes it from the 0.5–2 µm thin filaments of actinomycetoma).
*   **Culture:** 
    *   Specimen should ideally be obtained from a deep surgical biopsy. 
    *   Cultured on **Sabouraud dextrose agar** containing 0.5% yeast extract. Incubated at both 37°C and room temperature.
*   **Histopathology:** 
    *   Displays a suppurative granuloma with pseudoepitheliomatous hyperplasia. 
    *   The fungal grains are embedded in a neutrophilic infiltrate, surrounded by a granulomatous reaction composed of epithelioid cells, [[macrophages]], and Langhans giant cells.
    *   Special stains like **Periodic acid-Schiff (PAS) stain** and **Gomori methenamine silver (GMS) stain** beautifully highlight the hyphae and chlamydospores within the grain.
*   **Imaging:**
    *   **X-ray:** Assesses the extent of osteomyelitis and bone destruction. Severe lytic lesions are classically more frequent in eumycetoma than in actinomycetoma.
    *   **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic resonance imaging]] (MRI):** Highly specific. Frequently demonstrates the characteristic **"dot-in-a-circle" sign** (representing the fungal grains surrounded by inflammatory tissue).

> [!warning] Diagram Alert
> MRI scan of a foot demonstrating the classic 'dot in a circle' sign indicating mycetoma granules within granulomatous tissue

#### Differential Diagnosis: Eumycetoma vs. Actinomycetoma

| Feature | Eumycetoma | Actinomycetoma |
| :--- | :--- | :--- |
| **Causative Organism** | True fungi | Aerobic filamentous bacteria |
| **Progression** | Slow and indolent | Rapid and more inflammatory |
| **Grain Color** | Usually black or pale/white | Usually pale, white, yellow, or red (never black) |
| **Microscopy (Hyphae size)** | Thick (2–5 µm) | Thin (0.5–1.0 µm) |
| **Bone Involvement** | Lytic lesions are common | Osteosclerotic and lytic |
| **Response to Treatment** | Poor (requires prolonged antifungals + surgery) | Excellent (responds well to antibiotics) |

*Other differentials include [[chromoblastomycosis]], [[sporotrichosis]], [[tuberculosis verrucosa cutis]], and [[squamous cell carcinoma]].*

#### Treatment and Management
Management of eumycetoma is notoriously difficult and often requires a combined medical and surgical approach. 

**1. Antifungal therapy:**
Medical therapy alone is rarely curative but is essential to shrink the tumor pre-operatively and prevent recurrence post-operatively.
*   **[[Voriconazole]]:** The drug of choice, especially for infections caused by *Pseudallescheria boydii*.
*   **[[Itraconazole]]:** Administered at doses of 200–400 mg daily for 6 to 12 months (or until clinical remission is achieved).
*   **[[Amphotericin B]]:** Has been attempted for refractory cases, but overall efficacy is poor and toxicity is high.

**2. Surgical Intervention:**
*   **Early/Localized stage:** Complete surgical excision alongside antifungal coverage is often successful.
*   **Advanced stage:** Extensive debulking surgery. If there is massive bone destruction, intractable pain, or life-threatening secondary infections, **[[amputation]]** of the affected limb may become unavoidable.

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
