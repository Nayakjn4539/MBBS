---
status: pending
tags: []
subject: Dermatology
topic: Deep Fungal Infections
up: 130
---

# Chromoblastomycosis

### Chromoblastomycosis (Verrucous Dermatitis)

**Chromoblastomycosis** is a chronic, localized subcutaneous mycosis characterized by the progressive development of warty, verrucous plaques. It is caused by a group of melanin-producing, pigmented fungi known as dematiaceous fungi. 

#### Etiology and Pathogenesis
*   **Causative Organisms:** Multiple closely related fungi can cause the infection, including:
    *   *Fonsecaea pedrosoi* (Most common)
    *   *Phialophora verrucosa*
    *   *Fonsecaea compacta*
    *   *Cladosporium carrionii*
    *   *Phialophora dermatitidis*
*   **Natural Habitat:** Soil, decaying wood, and plant matter.
*   **Mode of Transmission:** Traumatic inoculation of the organism into the skin and subcutaneous tissue (e.g., via thorn pricks, splinters, or vegetable trauma). 
*   **Target Population:** Most frequently affects agricultural workers and farmers in tropical and subtropical regions.

#### Clinical Features
The infection evolves slowly over months to years and typically presents with the following characteristics:
*   **Site of Predilection:** Trauma-prone areas, predominantly the feet and lower legs.
*   **Primary Lesion:** Begins as a painless, indolent, warty papule at the site of inoculation.
*   **Progression:** The papule slowly enlarges and ulcerates, forming a brownish to black verrucous plaque or nodule with a raised border.
*   **Characteristic Appearance:** 
    *   The surface becomes a cauliflower-like hypertrophic plaque. 
    *   Characteristically studded with **black dots** (representing trans-epidermal elimination of fungal elements and cellular debris).
*   **Advanced Disease:** 
    *   The lesion transforms into a dry, hyperkeratotic mass that grossly deforms the limb, earning the moniker **"Mossy Foot"**.
    *   New crops of satellite warty papules emerge in the vicinity of the primary plaque.
*   **Complications:** 
    *   Unlike [[mycetoma]], the underlying bone and muscles are spared. 
    *   Extensive involvement can block deep lymphatics, leading to secondary elephantiasis.
    *   Secondary bacterial infection can cause pain and itching.
    *   Long-standing lesions carry a risk of malignant transformation into [[squamous cell carcinoma]].

> [!warning] Diagram Alert
> flowchart showing the progression of chromoblastomycosis from traumatic inoculation to mossy foot deformity

#### Investigations and Diagnosis
*   **[[KOH Mount|Potassium Hydroxide Mount]] (10% KOH):** 
    *   Scrapings from the scaly, verrucous surface (especially over the black dots) reveal pathognomonic **brown, thick-walled, round structures** that reproduce by equatorial septation rather than budding. 
    *   These are known as **sclerotic bodies**, **Medlar bodies**, or **copper pennies**.
*   **Histopathology:**
    *   *Epidermis:* Marked pseudoepitheliomatous hyperplasia combined with intraepidermal microabscesses (keratolytic abscesses).
    *   *Dermis:* Dense granulomatous infiltrate consisting of lymphocytes, plasma cells, histiocytes, neutrophils, and numerous multinucleated giant cells. 
    *   *Fungal Elements:* Pigmented fungal sclerotic bodies are seen lying free in the dermal microabscesses or engulfed within Langhans giant cells.
    *   *Stains used:* Hematoxylin and Eosin (H&E), Periodic acid-Schiff stain (PAS), and Wade-Fite stain. 
*   **Culture:** Inoculation on Sabouraud dextrose agar (SDA) yields slowly growing, heaped-up, dark/black colonies (due to melanin in the cell wall).

#### Differential Diagnosis

| Disease | Distinguishing Clinical & Histological Features |
| :--- | :--- |
| **Mycetoma** | Presents with tumefaction, multiple discharging sinuses, and macroscopic granules. Invades underlying muscle and bone. |
| **[[Tuberculosis verrucosa cutis]]** | Verrucous plaque commonly on hands/feet, but histology shows caseating granulomas and positive acid-fast bacilli. |
| **[[Blastomycosis]]** | Plaque with sharply delineated advancing borders and central atrophic healing. Microscopy shows broad-based budding yeast. |
| **Squamous cell carcinoma** | Can arise within long-standing chromoblastomycosis. Biopsy confirms invasive malignant keratinocytes and horn pearls. |

#### Treatment and Management
Treatment of chromoblastomycosis is notoriously difficult, with high rates of refractoriness and recurrence.

*   **Surgical Therapy:**
    *   **Excision:** Complete surgical excision with wide margins and plastic repair is the treatment of choice for early, small, and localized lesions.
*   **Medical Therapy:**
    *   **[[Itraconazole]]**: The oral drug of choice for extensive disease. Dose is 200–400 mg/day given for 6 to 12 months.
    *   **[[Terbinafine]]**: 500–1000 mg/day, highly effective alone or in combination with Itraconazole.
    *   **[[Posaconazole]]**: 800 mg/day, utilized in resistant cases.
    *   **[[Amphotericin B]]**: May be used intralesionally (e.g., 5 mg/mL in 2% lidocaine) for localized lesions, or systemically in highly refractory cases.
    *   **[[Flucytosine]]**: Sometimes used in combination regimens.
*   **Adjunctive Therapies:**
    *   Cryotherapy (liquid nitrogen), carbon dioxide laser vaporization, photodynamic therapy (PDT), and local hyperthermia can be used alongside antifungal medications.
    *   Amputation is considered a last resort in extreme, unmanageable cases causing severe limb deformity.

#### Memory Aid
> **C**hromoblastomycosis features: **C**auliflower lesions, **C**opper pennies (Medlar bodies), and **C**ladosporium (one of the causative agents). 
> **F**armers **P**lant **C**rops -> *Fonsecaea*, *Phialophora*, *Cladosporium* (The common dematiaceous fungi).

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
