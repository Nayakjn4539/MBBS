---
status: pending
tags: []
subject: Microbiology
topic: Mycology
up: 241
---

# Microsporum

Microsporum is a clinically important genus of dermatophytes, a group of fungi responsible for causing superficial mycoses commonly referred to as tinea or ringworm. These fungi utilize [[Keratinocytes|keratin]] as a primary source of nutrition, allowing them to selectively colonize and infect keratinized tissues. 

### Tissue Tropism
The precise identification of the involved tissue is critical for differentiating Microsporum from other dermatophyte genera.
*   **Infected Tissues**: Microsporum species readily infect the skin and [[hair]].
*   **Spared Tissues**: They distinctly do **NOT** infect [[Nail]].

### Clinical Manifestations
Infections caused by *Microsporum* are characterized by itching, scaling skin patches that may become inflamed.
*   **[[Tinea capitis]]**: Fungal infection of the scalp and hair follicles. *Microsporum canis* is a frequent cause of this condition, classically presenting as a "grey patch". The pattern of hair invasion is typically an **ectothrix infection**, meaning the arthroconidia are formed on the outside of the hair shaft.
*   **[[Tinea corporis]]**: Fungal infection of the glabrous body, leading to classic circular, dry, scaly, and itchy ringworm lesions.

### Morphology and Laboratory Diagnosis
Laboratory identification depends heavily on the microscopic evaluation of conidia and macroscopic colony characteristics on culture media.

> [!warning] Diagram Alert
> microscopic appearance of microsporum showing numerous thick-walled, rough, spindle-shaped macroconidia and rare microconidia

**1. Direct Microscopic Examination**
*   Specimens like skin scrapings or plucked hairs are treated with a **10% [[KOH mount]]** to digest keratin and reveal fungal elements.
*   Calcofluor white stain can also be utilized for enhanced fluorescent visualization.

**2. Culture Characteristics on Sabouraud's dextrose agar (SDA)**
Cultures are incubated at 26-28°C for up to 4 weeks. Identification relies on the morphology of the [[spores]]:
*   **Macroconidia**: They are numerous, thick-walled, rough, and classically **spindle-shaped** (or boat-shaped).
*   **Microconidia**: They are typically rare or completely absent.

**3. Special Diagnostic Tests**
*   **[[Wood's lamp examination]]**: Hair infected by certain *Microsporum* species will exhibit a characteristic **apple-green fluorescence** under ultraviolet light.
*   **Hair perforation test**: This test demonstrates the ability of the fungus to pierce hair shafts, producing wedge-shaped perforations; it is notably **positive** for *Microsporum canis*.

### Important Species of Microsporum
The epidemiology and clinical presentation vary based on the specific species and its natural habitat (which can be anthropophilic, zoophilic, or geophilic).

| Species | Macroscopic Appearance (Colony on SDA) | Microscopic Appearance |
| :--- | :--- | :--- |
| ***Microsporum canis*** | Cottony texture; distinct **orange pigment** on the reverse side. | Abundant macroconidia with characteristic spindle shape; microconidia are rare. |
| ***Microsporum gypseum*** | Powdery texture, folded, yellowish-green to buff-colored. | Numerous rough, thick-walled macroconidia. |
| ***Microsporum audouinii*** | Slow-growing, velvety texture, brownish coloration. | Both microconidia and macroconidia are rare or absent. |

### Differential Diagnosis of Dermatophytes
To distinguish *Microsporum* from other dermatophyte genera, evaluate the specific tissues attacked and the spore morphology.

| Dermatophyte Genus | Skin | Hair | Nail | Macroconidia Morphology |
| :--- | :--- | :--- | :--- | :--- |
| ***Microsporum*** | Yes | Yes | **No** | Numerous, thick-walled, rough, spindle/boat-shaped |
| ***[[Trichophyton]]*** | Yes | Yes | Yes | Rare, thin-walled, smooth, pencil-shaped |
| ***[[Epidermophyton]]*** | Yes | **No** | Yes | Numerous, smooth-walled, club-shaped |

### Treatment
Management depends on the site and severity of the infection.
*   **Topical Therapy**: Utilized for localized skin lesions. Agents include [[clotrimazole]], [[miconazole]], and [[tolnaftate]].
*   **Systemic Therapy**: Mandatory for infections of the hair/scalp (Tinea capitis) and widespread or refractory infections. Drugs of choice include oral griseofulvin (especially for the scalp), [[terbinafine]], or [[itraconazole]]. 

> **Mnemonic for Dermatophyte Tissue Tropism:**
> **M**icrosporum **M**isses **Nails** (Infects Skin and Hair only)
> **E**pidermophyton **E**xcludes **Hair** (Infects Skin and Nails only)
> **T**richophyton **T**argets **All** (Infects Skin, Hair, and Nails)

> **Mnemonic for Microsporum Conidia:**
> **M**icrosporum has **M**assive (Macroconidia) **S**pindles that are **R**ough.
> (Microconidia are rare).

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
