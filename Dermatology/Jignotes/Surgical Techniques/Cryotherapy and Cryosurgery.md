---
status: pending
tags: []
subject: Dermatology
topic: Surgical Techniques
up: 320
---

# Cryotherapy and Cryosurgery

## Overview and Cryogens
[[Cryosurgery]] is a versatile and cost-effective surgical modality used extensively for the targeted destruction of various benign, premalignant, and malignant skin lesions. 
*   **Liquid nitrogen:** The most widely utilized cryogen in dermatologic practice, possessing a boiling point of -195.6°C (often rounded to -196°C).
*   **Other Agents:** Alternative cryogens include ethyl chloride, carbon dioxide (CO2), [[nitric oxide]] (NO), and dry ice.

## Mechanism of Injury
The destruction of the target tissue via cryotherapy is mediated by a combination of physical, chemical, and vascular alterations.

*Mnemonic to remember the mechanism of action:* **M-I-C-E**
*   **M**echanical damage: Results from intracellular ice crystal formation and extracellular ice crystals. Rapid freezing creates intracellular ice crystals, which are significantly more destructive to the cell than extracellular crystals formed during a slow freeze.
*   **I**schemia: The freezing of local [[blood vessels]] causes vascular stasis and subsequent tissue ischemia.
*   **C**oncentration of electrolytes: Cells are exposed to high electrolyte concentrations in the surrounding nonfrozen or thawing fluid, leading to lethal osmotic shifts.
*   **E**xtended thaw: A slow thaw time maximizes tissue damage by increasing solute gradients and allowing for damaging recrystallization patterns.
*   *Note on repeated cycles:* Multiple freeze-thaw cycles further compound and increase the damage to the target lesion.

## Techniques of Application
*   **Spray Application:** Utilizes a handheld liquid nitrogen spray unit equipped with an adjustable nozzle to vary the stream size. The delivery can be finely focused by using an insulating cone or a disposable otoscope speculum (with the tip cut off), resulting in a deeper freeze and less damage to the surrounding uninvolved skin.
*   **Cotton-tipped Swab (Dipstick):** Often used as a gentler alternative for pediatric patients who may be frightened by the hissing sound and appearance of a spray device.

> [!warning] Diagram Alert
> flowchart demonstrating the step-by-step application of liquid nitrogen using a spray unit versus a cotton-tipped swab on a cutaneous lesion

## Clinical Indications

| Category | Examples of Pathologies |
| :--- | :--- |
| **Benign Neoplasms & Viral** | [[Human Papilloma Virus\|Verruca vulgaris]] (warts), [[Molluscum contagiosum]], [[Seborrheic keratosis]], [[Fibroepithelial Polyps\|Skin tags]], Pyogenic granuloma. |
| **Premalignant & Malignant** | Actinic keratoses, [[Basal cell carcinoma]]. |
| **Other Dermatoses** | Clear cell acanthoma, [[Chromoblastomycosis]] (smaller lesions), [[Aberrant healing of Skin Wounds\|Keloids]], [[Lupus vulgaris]] (for destroying lupoid nodules within scarred areas). |

## Specific Treatment Protocols

### Management of Common Warts (Verruca vulgaris)
*   Cryotherapy is considered a reasonable first-line therapy for non-plantar warts, demonstrating higher efficacy than salicylic acid.
*   Adequate freezing should visibly produce a blister after 1 or 2 days.
*   A sustained 10-second freeze utilizing a spray gun is more effective than simply freezing until a 2-3 mm halo forms around the wart.
*   The standard thaw time required for optimal destruction is generally 30 to 45 seconds.
*   A single freeze-thaw cycle is proven to be as effective as two cycles for most common warts.
*   The ideal treatment frequency is every 2 to 3 weeks, timed to coincide with the peeling off of the old blister.
*   The overall cure rate ranges from 20-50% when using repeated applications over several months.

### Management of Basal Cell Carcinoma (BCC)
*   The target temperature required for adequate tumor destruction is approximately -50°C, which can be measured precisely by a thermocouple.
*   Achieving this depth requires a thaw time of approximately 60 seconds and an extended freeze margin of roughly 5 mm around the lesion.
*   Local anesthesia is strictly required prior to freezing due to the severe pain associated with this depth of treatment.
*   The recurrence rate is less than 10% for primary, small, noninfiltrating (superficial and nodular) BCC treated in this manner.
*   Despite its utility, standard surgical excision is often preferred over curettage and cryosurgery for BCC due to higher cure rates, faster healing, and superior aesthetic outcomes.

## Complications and Contraindications

| Complications | Contraindications / High-Risk Conditions |
| :--- | :--- |
| Postprocedural pain (can persist for several days following aggressive treatment). | [[Aplastic Anemia\|Fanconi anemia]]. |
| Blistering (an expected consequence of effective therapy). | [[Cryoglobulinemia]]. |
| Hypopigmentation (due to high cold sensitivity of melanocytes). | Poor peripheral circulation. |
| Digital nerve damage (if freezing too deeply on the lateral aspects of a digit). | [[Raynaud phenomenon]]. |
| Scarring (generally infrequent). | Persons of color (due to a significantly elevated risk of permanent hypopigmentation). |
| Doughnut warts (characterized by central clearing with an annular recurrence pattern). | (Patients in these high-risk categories may develop severe blisters and exaggerated tissue necrosis). |

*Note on Digital Lesions:* Extreme caution is mandatory when treating periungual warts or other lesions on the fingers, as deep freezing can cause digital necrosis, permanent nail dystrophy, or sever the digital nerves.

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
