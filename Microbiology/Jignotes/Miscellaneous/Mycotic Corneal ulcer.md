---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 619
---

### Mycotic Corneal Ulcer

**Mycotic Corneal Ulcer** (also known as **Fungal Keratitis**) is a severe, vision-threatening infection of the [[cornea]] caused by various fungal pathogens. 

#### Etiological Agents
Several groups of fungi are responsible for causing ocular infections, including corneal ulcers. The most prominent agents identified are:

*   ***Fusarium species***: These are ubiquitous soil and plant saprophytes. In immunocompetent individuals, they are a primary cause of [[keratitis]], particularly associated with **contact lens wearers**.
*   ***[[Aspergillus flavus]]***: A filamentous mold that frequently causes ocular infections, as well as sinus and skin infections.
*   ***Microsporidia***: Eukaryotic, spore-forming obligate intracellular parasites (now classified under Kingdom Fungi) that can cause corneal lesions and keratoconjunctivitis, typically presenting as [[AIDS#Opportunistic Infections|opportunistic infections]] in immunocompromised hosts (e.g., HIV-positive patients).

> **Mnemonic:** To remember the key fungal agents causing corneal ulcers, think of **F A M**ily eyes:
> **F** - *Fusarium*
> **A** - *[[Aspergillus]]*
> **M** - *Microsporidia*

#### Clinical Specimen Collection
Proper specimen collection is critical for accurate diagnosis. 
1.  **Corneal scrapings**: The specimen of choice for direct evaluation of corneal ulcers. 
2.  **Conjunctival swabs**: Can also be collected to culture accompanying exudates.

> [!warning] Diagram Alert
> Flowchart outlining the stepwise laboratory diagnosis of mycotic corneal ulcer from corneal scraping collection to direct microscopy and culture identification

#### Laboratory Diagnosis
The diagnosis of a Mycotic Corneal Ulcer relies heavily on direct microscopic visualization of the fungal elements from the corneal scrapings and subsequent culture.

**1. Direct Microscopy**
Rapid evaluation of the specimen can be performed using various stains and wet mounts:
*   **Potassium hydroxide (KOH) preparation**: The clinical specimen is treated with 10% KOH (or 20-40% for tougher tissues). The KOH digests the host cellular material and keratin, allowing the fungal hyphae to be clearly visualized.
*   **Calcofluor white stain**: A highly sensitive fluorescent stain that binds directly to the [[cellulose]] and chitin present in the fungal cell wall. When examined under UV light, the fungal elements fluoresce brightly.
*   **Gram stain**: Useful for identifying yeast-like fungi, which appear as gram-positive (dark purple) budding yeast cells.
*   **Histopathological Stains**:
    *   **Periodic acid-Schiff (PAS) stain**: Stains live fungi a magenta/deep pink color against a blue background.
    *   **Gomori methenamine silver (GMS) stain**: Stains both live and dead fungi black against a pale green background by targeting the polysaccharide component of the fungal cell wall.

**2. Fungal Culture**
*   Specimens are inoculated onto **Sabouraud dextrose agar** (SDA). 
*   SDA has a low pH of 5.0, which optimally supports fungal growth while simultaneously inhibiting bacterial contaminants.
*   Cultures are typically incubated at 25°C to 28°C and observed for characteristic macroscopic colony morphology (e.g., texture, pigmentation).

**3. Microscopic Identification of Isolates**
Fungal growth from the culture is analyzed using a **Lactophenol cotton blue** (LPCB) tease mount or slide culture:
*   ***Fusarium species***: LPCB mounts reveal hyaline, septate hyphae bearing characteristic sickle-shaped, large macroconidia and round microconidia.
*   ***Aspergillus species***: LPCB mounts reveal narrow, septate hyphae with characteristic acute-angle (45-degree), dichotomous branching.

#### Important Differential Diagnoses
When evaluating a patient for a Mycotic Corneal Ulcer, other microbial causes of keratitis and corneal lesions must be ruled out:
*   **[[Acanthamoeba keratitis]]**: Caused by the free-living amoeba *[[Acanthamoeba]]*. Like *Fusarium*, it is strongly associated with contact lens wearers. Diagnosis involves detecting trophozoites with spine-like pseudopodia (acanthopodia) or double-walled cysts in corneal scrapings.
*   **[[Herpes simplex virus]] (HSV)**: Can cause severe keratoconjunctivitis leading to corneal scarring and eventual blindness.

#### Treatment and Management
Treatment strategies depend on the specific fungal pathogen isolated:
*   **For Filamentous Fungi (*Fusarium*, *Aspergillus*)**: Often treated with topical or systemic antifungals. Severe infections may require aggressive intervention with agents like **[[Amphotericin B]]** or specialized azoles, along with surgical debridement of necrotic tissue.
*   **For *Microsporidia* lesions**: Ocular infections presenting as corneal lesions can be managed with topical agents such as **topical itraconazole** and **topical propamidine**.

#### Summary of Fungal Agents

| Fungal Pathogen | Key Microscopic/Culture Features | Clinical Notes |
| :--- | :--- | :--- |
| ***Fusarium* spp.** | Sickle-shaped macroconidia on LPCB | Major cause of keratitis in contact lens wearers. |
| ***Aspergillus flavus*** | Narrow, septate hyphae with acute-angle branching | Significant cause of ocular and sinus infections. |
| ***Microsporidia*** | Spore-forming obligate intracellular parasite | Causes corneal lesions, particularly in immunocompromised patients. |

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
