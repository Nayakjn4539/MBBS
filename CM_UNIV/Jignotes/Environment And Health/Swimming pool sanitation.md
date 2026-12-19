---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 468
---

### SWIMMING POOL SANITATION

A swimming pool is a highly dynamic environment susceptible to continuous contamination by its users. Proper sanitation is essential to prevent waterborne disease outbreaks and maintain a safe recreational space.

#### Sources of Contamination and Pollutants
Swimming pool water is continuously exposed to various types of pollutants:
*   **Biological Contaminants:** Faecal contamination and microorganisms from the skin, genitourinary tract, and nasopharynx of bathers.
*   **Particulate Matter:** Mucus, saliva, sputum, dead epithelial cells, sand, mud, and occasionally bird droppings.
*   **Soluble Matter:** Solutes like ammonia, albuminoid, and nitrate nitrogen derived from the bathers' sweat and urine. 

#### Health Hazards 
A poorly maintained swimming pool acts as a vehicle for several infectious diseases. 

**Mnemonic to remember Health Hazards:** **F**unny **E**lephants **R**un **I**nto **A**ccidents
*   **F**ungal & Viral Skin Infections: *Epidermophyton* and *Trichophyton* (Athlete's foot), Papilloma virus (Plantar warts).
*   **E**ye, Ear, Nose, and Throat infections (e.g., conjunctivitis, otitis externa).
*   **R**espiratory Tract Infections (Upper respiratory tract).
*   **I**ntestinal Infections (e.g., from accidental ingestion of faecally contaminated water).
*   **A**ccidents and physical injuries.

*Clinical Relevance:* Patients presenting with recurrent "swimmer's ear" (Otitis externa) or persistent plantar warts should always be asked about their swimming pool habits. Educating these patients to avoid pools until the infection clears is a core public health responsibility to prevent further communal spread.

#### Sanitation and Surveillance Measures
Strict regulations must be posted conspicuously and enforced by the pool management:

1.  **Capacity Standards:** The recommended minimum area is **2.2 sq. meters (24 sq. ft.) per swimmer** to prevent overcrowding.
2.  **Medical Exclusions:** Persons suffering from skin diseases, sore eyes, cold, nasal/ear discharge, or any communicable disease must be strictly barred from entering.
3.  **Personal Hygiene (Pre-Swim):**
    *   All bathers must empty their bladder and use the toilet before entry.
    *   A cleansing shower bath in the nude with soap and water is mandatory.
    *   **Foot Bath:** Before entering the tank, bathers must dip their feet in a small tank containing Sodium Thiosulphate, Sodium Hypochlorite, or bleaching powder to prevent fungal transmission.
4.  **Behavioral Rules:** Spitting, spouting of water, and blowing the nose inside the pool are strictly prohibited.
5.  **Environmental Hygiene:** Shower rooms, walkways, and pool decks must receive daily disinfection to destroy bacterial, viral, and fungal agents. The pool surround should be 1.4 meters wide and slope outwards.

> [!warning] Diagram Alert
> Flowchart demonstrating the path of a swimmer from the locker room -> toilet -> soap shower -> foot bath -> pool entry, highlighting the hygiene barriers at each step

#### Water Purification & Treatment
There are two main systems for pool purification:

*   **Continuous Method (Ideal):** Pool water passes continuously through a **rapid sand filter** located beside the tank. 
    *   The filtration rate is set so that *all* the water in the pool is re-filtered in **less than 6 hours**.
    *   **Water Replacement:** Up to **15%** of the pool water must be replaced by fresh water every day. This prevents the buildup of organic solutes (ammonia, nitrates) that inhibit the bactericidal activity of chlorine.
*   **Fill and Empty System (Not Ideal):** Occasional doses of disinfectant are applied, and the pool is completely emptied once every 14 days to scrub the walls and floors.

#### Chlorination and Chemical Standards
Chlorination is the most widely used and reliable method for pool disinfection. 

| Parameter | Recommended Standard | Rationale |
| :--- | :--- | :--- |
| **Free Residual Chlorine** | **> 1.0 mg/litre (1 ppm)** | Provides a continuous margin of safety against newly introduced bacterial and viral agents. |
| **pH Level** | **7.4 – 7.8** | Maximizes the efficacy of hypochlorous acid while minimizing eye irritation for bathers. |
| **Bacteriological Quality** | Match drinking water standards | Ensures absolute safety against faecal-oral and mucosal pathogen transmission. |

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
