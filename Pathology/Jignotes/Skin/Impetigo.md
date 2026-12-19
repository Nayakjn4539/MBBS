---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 941
---

# Impetigo

*Important Note: While the primary causative organisms and renal complications of this disease are directly derived from the provided sources, detailed clinical features, pathogenesis, and histopathological morphology are drawn from external medical knowledge and should be independently verified.*

### Definition
Impetigo is a highly contagious, superficial bacterial infection of the skin primarily affecting the [[epidermis]]. It is most frequently observed in children and often occurs in areas of minor skin trauma, insect bites, or poor hygiene.

### Etiology
The disease is predominantly caused by pyogenic Gram-positive bacteria:
*   **[[Staphylococcus aureus]]:** The most common causative agent globally. It is a pyogenic, nonmotile, Gram-positive bacterium that forms grape-like clusters.
*   **[[Streptococcus pyogenes]]:** Also known as Group A $\beta$-hemolytic streptococcus (GAS). It is a well-known cause of impetigo, as well as other infections like pharyngitis, [[Streptococcal infections|scarlet fever]], and [[erysipelas]]. 

### Pathogenesis
1. **Entry:** Bacteria enter through a breach in the normal skin barrier (e.g., abrasions, eczema, insect bites).
2. **Colonization & Toxin Production:** The bacteria multiply in the superficial epidermis. In specific variants (like bullous impetigo), Staphylococcus aureus produces an exfoliative toxin (Toxin A).
3. **Cleavage:** The exfoliative toxin acts as a protease that specifically cleaves Desmoglein 1, a crucial desmosome protein responsible for keratinocyte adhesion in the superficial epidermis.
4. **Blister Formation:** This cleavage results in acantholysis (loss of intercellular connections) and the formation of a subcorneal blister or pustule.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Impetigo from minor skin trauma to the cleavage of Desmoglein 1 by exfoliative toxins resulting in a subcorneal blister.

### Clinical Classification & Features

| Feature | Non-bullous Impetigo | Bullous Impetigo |
| :--- | :--- | :--- |
| **Frequency** | Most common (~70% of cases) | Less common (~30% of cases) |
| **Primary Organism** | Staphylococcus aureus & Streptococcus pyogenes | Almost exclusively Staphylococcus aureus |
| **Characteristic Lesion** | Vesicles or pustules that easily rupture | Flaccid, fluid-filled bullae that rupture leaving a thin rim |
| **Crust Appearance** | Classic thick, **honey-colored crusts** | Thin, varnish-like light brown crusts |
| **Common Sites** | Face (around nose and mouth), extremities | Trunk, axillae, diaper region in infants |

### Histopathology (Microscopic Morphology)
Microscopic examination of the skin lesions reveals characteristic superficial changes:
*   **Location:** The primary pathology is localized to the upper epidermis, specifically just below the stratum corneum.
*   **Inflammatory Infiltrate:** Presence of a subcorneal pustule filled with numerous [[Leukocyte Classification#Neutrophils|neutrophils]], serum, and cellular debris.
*   **Epidermal Changes:** Acantholysis is prominently seen in the bullous variant, leading to a split in the granular layer. Associated spongiosis (intercellular edema) may be present in the surrounding epidermis.
*   **Organisms:** A Gram stain of the tissue or exudate will typically reveal Gram-positive cocci in clusters (Staphylococci) or chains (Streptococci).

### Complications
While usually self-limiting and localized, impetigo can lead to severe systemic complications if caused by specific bacterial strains:
*   **Poststreptococcal Glomerulonephritis (PSGN):** A nephritic syndrome that arises typically 2 to 6 weeks after a skin infection (impetigo) caused by "nephritogenic" strains of Group A $\beta$-hemolytic streptococcus. It is mediated by immune complex deposition in the kidney glomeruli. *Note: Unlike Rheumatic Fever, which typically follows streptococcal pharyngitis, PSGN can follow both pharyngitis and impetigo.*
*   **[[Cellulitis]]:** Spread of infection to the deeper dermis and subcutaneous tissues.
*   **[[Staphylococcal Scalded Skin Syndrome]] (SSSS):** Can occur in infants if the exfoliative toxin enters the systemic circulation.

### Easy to Remember Mnemonic
To remember the key features of Impetigo, use the mnemonic **IMPETIGO**:
*   **I** – **I**nfection of the superficial skin (epidermis)
*   **M** – **M**aculopapular to vesicular/bullous lesions
*   **P** – **P**yogenes (*Streptococcus pyogenes*) & *Staphylococcus aureus*
*   **E** – **E**xtremely contagious
*   **T** – **T**hick **honey-colored crusts**
*   **I** – **I**tchy (pruritic) lesions
*   **G** – **G**lomerulonephritis (PSGN) risk
*   **O** – **O**ften seen in children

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
