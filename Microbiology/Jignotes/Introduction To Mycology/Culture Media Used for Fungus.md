---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Mycology
up: 232
---

# Culture Media Used for Fungus

### Fungal Culture Media

Cultivation is essential for the isolation and correct identification of fungi from clinical specimens. Because fungi are eukaryotes and generally grow slower than bacteria, their culture requirements and media compositions differ significantly from routine bacteriological media. 

#### Routine and Standard Media
*   **Sabouraud's dextrose agar (SDA):** The most commonly used universal medium in diagnostic mycology. 
    *   **Composition:** Contains 1% peptone and 4% dextrose. 
    *   **pH:** Maintained at an acidic pH of 5.0 to 5.6, which naturally inhibits the growth of most contaminating bacteria while allowing fungal colonies to form.
*   **Neutral SDA (Emmons' modification):** A variant of standard SDA.
    *   **Composition:** Contains 1% neopeptone and 2% dextrose.
    *   **pH:** Adjusted to a neutral pH of 7.2, which improves the recovery of certain sensitive fungi but requires antibiotic supplementation to prevent bacterial overgrowth.

#### Enriched Media
Used for the cultivation of fastidious fungi (e.g., Cryptococcus and [[Histoplasmosis|Histoplasma]]):
*   **Brain heart infusion agar (BHI agar):** Highly nutritious medium used to grow fastidious systemic dimorphic fungi and yeasts.
*   **Blood agar:** Can also support the growth of various fungi, often used in conjunction with other media to observe fungal morphology at 37°C.

#### Nutritionally Deficient Media
These media intentionally lack rich nutrients to stress the fungi, thereby stimulating them to produce specific diagnostic structural forms (like spores).
*   **Corn meal agar:** Used primarily to stimulate the production of chlamydospores by [[Candida albicans]].
*   **Rice starch agar:** Similar function to corn meal agar; encourages characteristic sporulation patterns.

#### Selective and Differential Media
*   **Niger seed agar and Bird seed agar:** Selective media utilized specifically for the growth of [[Cryptococcus neoformans]]. The fungus utilizes precursors in the medium to produce [[melanin]], resulting in characteristic **brown-colored colonies**.
*   **CHROMagar Candida medium:** A selective and differential medium used for the rapid identification and speciation of various Candida species. Different species yield distinct, vibrantly colored colonies based on specific enzymatic reactions.
*   **Potato dextrose agar (PDA):** Often used to stimulate characteristic sporulation and pigmentation in dermatophytes.

### Culture Additives and Inhibitors
To prevent overgrowth by environmental contaminants or rapid-growing normal flora, specific inhibitory agents are frequently added to fungal media:
*   **Antibacterial antibiotics:** [[Chloramphenicol]] and [[gentamicin]] are routinely added to inhibit normal bacterial flora.
*   **Antifungal antibiotics:** Cycloheximide (also known as actidione) is added to inhibit rapid-growing saprophytic environmental molds that might overgrow slower-growing pathogenic dimorphic fungi and dermatophytes.

### Culture Incubation Conditions
*   **Temperature:** Most fungi grow well at **25°C to 30°C**. 
    *   **Dimorphic fungi** require duplicate incubation: one set at **25°C** (to demonstrate the mycelial form/mold form) and another at **37°C** (to demonstrate the yeast form).
*   **Equipment:** Specially designed **BOD incubators** (Biological oxygen demand incubators) are used in diagnostic mycology because they are capable of precisely maintaining lower ambient temperatures (e.g., 25°C).
*   **Time:** Plates should be incubated for a minimum of **2 to 3 weeks**, as many pathogenic fungi (especially agents of [[subcutaneous mycoses]] and systemic mycoses) are slow growers.

### Fungal Culture Media Summary

| Culture Medium | Primary Indication / Key Feature |
| :--- | :--- |
| **Sabouraud's dextrose agar** | Universal isolation of fungi; acidic pH inhibits bacteria |
| **Emmons' modification** | Neutral pH (7.2); better recovery of fastidious fungi |
| **Brain heart infusion agar** | Enriched medium for fastidious and dimorphic fungi |
| **Corn meal agar** | Induces chlamydospore formation in Candida albicans |
| **Bird seed agar** | Selective for Cryptococcus neoformans (brown colonies) |
| **CHROMagar Candida** | Speciation of Candida species by colony color |
| **Potato dextrose agar** | Enhances sporulation in dermatophytes |

### Culture Identification Methods
Once growth appears on the culture media, correct identification relies on macroscopic and microscopic appearance.

**1. Macroscopic Appearance (Colony Morphology)**
*   **Rate of Growth:** 
    *   *Rapid (<5 days):* Saprophytes, yeasts, and opportunistic agents.
    *   *Slow (1-4 weeks):* Agents of systemic mycoses and subcutaneous mycoses.
*   **Texture:** Glabrous (waxy/leathery), velvety, yeast-like, cottony, or granular/powdery.
*   **Topography:** Rugose (radial grooves), folded, verrucose, or cerebriform (brain-like).
*   **Pigmentation:** Noted on both the obverse (front) and reverse (back) of the culture plate.

**2. Microscopic Appearance**
*   **Teased mount:** A small portion of the colony is teased apart using needles and mounted in **Lactophenol cotton blue (LPCB)** stain. 
    *   *Phenol* acts as a disinfectant.
    *   *[[Metabolic Acidosis|Lactic acid]]* preserves morphology.
    *   *[[Glycerol]]* prevents drying.
    *   *Cotton blue* stains fungal elements.
*   **Slide culture:** The most accurate method for observing *in situ* undisturbed microscopic morphology of [[spores]] and conidiophores.

> [!warning] Diagram Alert
> Slide culture technique showing a square agar block inoculated with fungus, placed between a sterile glass slide and a coverslip, resting on a bent glass rod over moist filter paper in a petri dish

**Mnemonic:** 
To remember the components of Lactophenol cotton blue (LPCB) stain, use **PLGC**:
*   **P**henol (kills)
*   **L**actic acid (preserves)
*   **G**lycerol (prevents drying)
*   **C**otton blue (stains)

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
