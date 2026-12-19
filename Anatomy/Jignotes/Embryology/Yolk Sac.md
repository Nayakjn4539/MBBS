---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 180
---

# Yolk Sac

### Formation and Development

The development of the yolk sac occurs in distinct stages during early embryogenesis, transforming alongside the growing embryo. 

**1. Primary Yolk Sac**
*   Forms during the second week of development.
*   Flattened cells arising from the hypoblast spread and line the inner surface of the blastocystic cavity.
*   This newly formed lining is known as Heuser's membrane (exocoelomic membrane), and the cavity it encloses is now termed the primary yolk sac.

**2. Secondary Yolk Sac**
*   As the extraembryonic mesoderm forms and splits to create the extraembryonic coelom (chorionic cavity), the primary yolk sac is compressed and significantly reduced in size.
*   The lining cells change from a flattened shape to a cubical shape. 
*   This newly remodeled, smaller structure is the secondary yolk sac.

**3. Definitive Yolk Sac**
*   During the fourth week, the embryo undergoes cephalocaudal (head and tail) and lateral folding. 
*   The dorsal portion of the yolk sac is incorporated into the body of the embryo to form the primitive gut tube (foregut, midgut, and hindgut).
*   The ventral portion remains outside the embryo as the definitive yolk sac. 
*   It maintains a temporary connection to the midgut via a narrow tube called the vitellointestinal duct (yolk stalk). 

> [!warning] Diagram Alert
> Stages of yolk sac development showing the transition from primary to secondary yolk sac, and the eventual formation of the primitive gut tube and vitellointestinal duct

### Structural Features 

The wall of the secondary and definitive yolk sac is composed of two layers:
*   **Inner Layer:** An epithelial parietal hypoblast layer (endodermal origin).
*   **Outer Layer:** A coating of extraembryonic splanchnopleuric mesoderm.
*   Between these two layers, a diffuse capillary plexus develops, which eventually drains into the embryo via the vitelline veins.

### Functions of the Yolk Sac

Although it does not contain actual yolk in humans, the yolk sac is critical for early embryonic survival and organogenesis. 

*   **Early Nutrition and Absorption:** Before the [[placenta]] is fully established, the yolk sac absorbs nutrients from the [[chorionic cavity]]. Transcriptomic studies indicate it plays a key role in the uptake and processing of macronutrients and micronutrients, specifically cholesterol and lipids.
*   **Haemopoiesis (Blood Formation):** It is the very first site of blood cell and blood vessel formation ([[angiogenesis]] and vasculogenesis). This begins in the mesodermal wall of the yolk sac during the 3rd week of development. Notably, the erythrocytes produced in the yolk sac are nucleated. 
*   **Source of Germ Cells:** During the 3rd week, primordial germ cells appear in the endodermal wall of the yolk sac near the origin of the [[allantois]]. These cells later migrate along the dorsal mesentery of the hindgut to reach the developing gonads (testes or ovaries).
*   **Gut Tube Formation:** The dorsal roof of the yolk sac is directly incorporated into the embryo to form the epithelial lining of the entire gastrointestinal tract and respiratory system.

**Mnemonic for Yolk Sac Functions:**
**B**aby **G**ets **G**ood **N**utrition!
*   **B**lood formation (1st site of haemopoiesis)
*   **G**ut tube formation (roof becomes primitive gut)
*   **G**erm cells (primordial germ cells originate here)
*   **N**utrition (early nutrient transfer)

### Summary of Yolk Sac Stages

| Stage | Timing | Key Morphological Changes |
| :--- | :--- | :--- |
| **Primary** | 2nd Week | Lined by flattened cells (Heuser's membrane) derived from hypoblast. |
| **Secondary** | 2nd-3rd Week | Reduced in size; lined by cubical cells; surrounded by extraembryonic mesoderm. |
| **Definitive** | 4th Week | Gut tube incorporated into embryo; connects to midgut via vitellointestinal duct. |

### Fate of the Yolk Sac

*   After postmenstrual week 9, the cellular components of the yolk sac wall begin to degenerate as its functions are entirely subsumed by the placenta and fetal liver.
*   The vitellointestinal duct normally obliterates and disappears completely by the 6th week of intrauterine life.
*   The remnants of the yolk sac can sometimes be seen as a tiny cyst near the attachment of the [[umbilical cord]] on the placenta.

### Clinical Correlates & Anomalies

Failure of the yolk sac and its connections to properly regress leads to several clinical conditions:

*   **[[Meckel's Diverticulum]] (Diverticulum Ilei):** The most common congenital anomaly of the gastrointestinal tract (occurring in ~2% of the population). It is caused by the persistence of the proximal part of the vitellointestinal duct. It presents as an outpocketing of the [[ileum]], typically located about 2 feet proximal to the ileocaecal valve. It may contain ectopic gastric or pancreatic tissue and can cause painless rectal bleeding or mimic appendicitis.
*   **Vitelline Fistula:** Occurs if the entire vitellointestinal duct remains patent, creating a direct communication between the [[umbilicus]] and the midgut. This results in the discharge of meconium/feces from the umbilicus.
*   **Vitelline Cyst (Enterocystoma):** Occurs when both ends of the vitellointestinal duct obliterate, but the middle portion remains patent and forms a fluid-filled cyst.
*   **Fibrous Band Strangulation:** The duct may obliterate but leave behind a fibrous cord connecting the ileum to the anterior abdominal wall. Coils of intestine can twist around this band, leading to intestinal obstruction or [[volvulus]].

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
