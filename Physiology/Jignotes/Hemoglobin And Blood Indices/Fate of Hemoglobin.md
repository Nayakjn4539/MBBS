---
status: pending
tags: []
subject: Physiology
topic: Hemoglobin And Blood Indices
up: 432
Date: 2026-06-15
Time: 12:18
video link:
---

# Fate of Hemoglobin

After a normal lifespan of approximately 120 days, senescent `red blood cells (RBCs) are degraded, and the [[hemoglobin]] (Hb) contained within them undergoes systematic metabolic destruction. The degradation of hemoglobin is primarily handled by the body's macrophage systems, with a smaller proportion occurring directly within the bloodstream.

#### 1. Extravascular Destruction (Major Pathway)

The vast majority of senescent `red blood cells` are identified and phagocytosed by [[macrophages]] of the `reticuloendothelial system (also known as the tissue macrophage system), heavily concentrated in the [[spleen]], `liver, and `bone marrow. Upon RBC breakdown, the `hemoglobin`molecule is cleaved into its two main functional components:`globin and [[heme]].

- **Fate of Globin:**
  - The `globin` chains are protein structures.
  - Within the `macrophages`, globin is degraded and broken down into its constituent [[amino acids]].
  - These `amino acids` are returned to the body's metabolic pool, where they are reutilized for new `protein synthesis.
- **Fate of Heme:**
  - `Heme` is a complex structure composed of a protoporphyrin ring surrounding a central [[iron]] atom.
  - **Iron (`Fe2+):** The `iron` is successfully detached from the heme complex, recycled, and returned to the body's iron pool to be used once again for new `hemoglobin synthesis in the `bone marrow`.
  - **Protoporphyrin Ring:** This is the _only_ component of `hemoglobin` that cannot be recycled by the body and must be excreted.
    - The microsomal enzyme `heme oxygenase (or `heme oxidase) cleaves the porphyrin ring, releasing [[carbon monoxide]] (CO) and yielding a green pigment known as `biliverdin.
    - `Biliverdin` is immediately reduced by the enzyme `biliverdin reductase to form a yellow-colored pigment called [[bilirubin]].

> [!warning] Diagram Alert
> Flowchart demonstrating the breakdown of Hemoglobin into Heme and Globin, the recycling of Iron and Amino Acids, and the enzymatic conversion of the Protoporphyrin ring to Biliverdin and then to Bilirubin.

#### 2. Intravascular Destruction (Minor Pathway)

A small fraction of `red blood cells` are destroyed directly within the circulation (e.g., due to severe trauma, `cardiac valve hemolysis, or complement-mediated attacks).

- Free `hemoglobin` released directly into the [[Blood|blood plasma]] immediately binds to `haptoglobin, a specialized plasma glycoprotein.
- The Hb-haptoglobin complex travels to the `liver`, where it is internalized, and the `heme`is converted to`iron`and`biliverdin`by hepatic`heme oxygenase`.
- Any free `heme` remaining in the plasma strongly binds to `hemopexin (another plasma glycoprotein).
- When the binding capacity of `hemopexin` is completely saturated, excess `heme` attaches to [[albumin]] to form a complex known as `methemalbumin.

#### 3. Metabolism and Excretion of Bilirubin

The `bilirubin` created from hemoglobin degradation is extremely insoluble in water and must be processed for elimination from the body:

- **Plasma Transport:** Unconjugated `bilirubin` binds tightly to plasma `albumin` to be transported safely through the bloodstream to the `liver`.
- **Conjugation:** Inside the [[Bilirubin Metabolism|hepatocytes]], `bilirubin`is conjugated with[[glucuronic acid]] to massively increase its water solubility.
- **Intestinal Excretion:** The conjugated `bilirubin` is secreted in the [[bile]] into the small intestine, where intestinal bacteria eventually convert it into `stercobilinogen. The majority is excreted in the feces.
- **Renal Excretion:** Approximately 20% of the metabolized pigment is reabsorbed from the gut, enters the `kidneys, and is excreted in the urine as `urobilinogen.

#### Applied Physiology & Clinical Significance

- **[[Pre-Hepatic Jaundice|Hemolytic Jaundice]]:** Excessive `hemolysis leads to the rapid destruction of `red blood cells`, causing an overwhelming accumulation of `bilirubin`in the body, presenting clinically as[[jaundice]].
- **Hemoglobinuria:** In severe intravascular hemolysis, once the binding capacity of `haptoglobin`is exceeded, free`hemoglobin` filters through the kidneys and appears in the urine.
- **Dark Stool:** An increased rate of `hemolysis` leads to massively elevated levels of `fecal stercobilinogen, which can cause the patient's stool to appear dark-brown in color.

**Mnemonic:**
To remember the sequence of Heme degradation enzymes and their specific products, use: **H**e **O**nly **B**rings **R**ed **B**alloons

- **H**eme
- **O**xygenase (`Heme oxygenase`)
- **B**iliverdin
- **R**eductase (`Biliverdin reductase`)
- **B**ilirubin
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