---
status: pending
tags: []
subject: Biochemistry
topic: Plasma Proteins
up: 610
---
# Albumin

Albumin is the most abundant plasma protein, constituting approximately 60% of total plasma proteins. Its normal concentration ranges from 3.5 to 5.0 g/dL. It plays an indispensable role in maintaining fluid balance, transporting hydrophobic substances, and serving as a nutritional reserve.

#### Biochemistry and Structure
*   **Molecular Characteristics:** It is a globular protein with an ellipsoidal shape. It consists of a single polypeptide chain containing 585 amino acids linked by 17 disulfide bonds. It has a molecular weight of 69,000 Daltons.
*   **Electrophoretic Mobility:** It has a low isoelectric pH (pI = 4.7). Consequently, at the alkaline pH of standard [[Biochemistry/Jignotes/Plasma Proteins/Electrophoresis]] (pH 8.6), it is highly negatively charged and migrates fastest toward the anode, forming the largest peak.
*   **Synthesis:** Albumin is exclusively synthesized by the [[Bilirubin Metabolism|hepatocytes]] of the liver. The liver produces about 12 g/day, representing roughly 25% of total hepatic protein synthesis.
*   **Post-Translational Processing:** It is synthesized as a preproprotein (preproalbumin). The signal peptide is cleaved in the rough endoplasmic reticulum, and an additional hexapeptide is removed from the N-terminal in the [[Golgi apparatus]] before it is secreted into the blood.
*   **Half-Life:** The biological half-life of albumin in circulation is approximately 20 days.

#### Functions of Albumin

**1. Maintenance of Colloidal Osmotic Pressure**
*   Because of its high concentration and relatively low molecular weight, albumin is responsible for 70% to 80% of the colloidal osmotic pressure (oncotic pressure) of blood plasma (approximately 25 mm Hg).
*   It regulates the distribution of water between the intravascular compartment and the interstitial spaces. According to the Starling hypothesis, this oncotic pressure counteracts the outward hydrostatic pressure, preventing fluid from leaking into tissues.

> [!warning] Diagram Alert
> Starling forces showing hydrostatic pressure pushing fluid out of the arteriole and colloidal osmotic pressure exerted by albumin pulling fluid back into the venule

**2. Transport Function**
Being a water-soluble molecule, albumin acts as a versatile carrier protein for various hydrophobic, lipid-soluble compounds that would otherwise be insoluble in plasma.

| **Category** | **Molecules Transported by Albumin** |
| :--- | :--- |
| **Metabolites** | [[Free fatty acids]] (NEFA), [[Bilirubin Metabolism\|unconjugated bilirubin]] |
| **Hormones** | [[Steroid hormones]] (e.g., [[cortisol]]), [[thyroxine]] (T3 and T4) |
| **Minerals/Ions** | [[Calcium]] (protein-bound fraction), [[copper]] (loosely bound, easily exchangeable to tissues) |
| **Drugs** | [[Aspirin#Aspirin\|Aspirin]], [[sulfonamides]], penicillin, [[barbiturates]] |

*Mnemonic to remember Albumin's transport targets:*
**F-A-T C-A-B-S**
*   **F**ree fatty acids
*   **A**spirin
*   **T**hyroxine
*   **C**alcium / **C**opper
*   **A**lbumin (itself)
*   **B**ilirubin (unconjugated)
*   **S**teroids / **S**ulfonamides

**3. Nutritional Function**
*   Tissue cells can take up albumin via pinocytosis and degrade it into its constituent amino acids. It serves as a transportable reserve of [[proteins#Essential Amino Acids|essential amino acids]] for extrahepatic cells, especially during periods of malnutrition.

**4. Buffering Action**
*   Due to its high concentration and multiple histidine residues, albumin has the maximum buffering capacity among plasma proteins, aiding in the maintenance of normal blood pH.

#### Clinical Significance and Disorders

**1. Hypoalbuminemia and Edema**
A significant decrease in plasma albumin (< 2.0 to 2.5 g/dL) drastically lowers the colloidal osmotic pressure, leading to the accumulation of water in interstitial tissues, resulting in [[edema]] and [[ascites]].
*   **Decreased Synthesis:** Occurs in severe [[Chronic Liver Disease|liver disease]] (e.g., [[Liver cirrhosis]], [[Acute viral Hepatitis\|viral hepatitis]]) and severe protein-energy malnutrition (e.g., [[Kwashiorkor]]).
*   **Increased Loss:** Occurs in [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]] (massive loss in urine), protein-losing enteropathy (exudation into the GI tract), and severe burns (loss through skin lesions).

**2. Altered A/G Ratio**
*   The normal albumin/globulin ratio (A/G ratio) is 1.2:1 to 2.5:1.
*   In conditions like liver cirrhosis or nephrotic syndrome, albumin levels fall while the reticuloendothelial system compensatorily increases globulins. This causes the A/G ratio to become altered or reversed (e.g., < 1).

**3. Microalbuminuria and Proteinuria**
*   The glomeruli normally prevent the filtration of large proteins. However, in glomerular damage, albumin leaks into the urine (albuminuria).
*   **Microalbuminuria:** The excretion of 30 to 300 mg of albumin per day. It is an early, highly predictive marker of [[diabetic nephropathy]] and progressive [[chronic kidney disease]].

**4. Drug Interactions and Kernicterus**
*   Drugs like aspirin or sulfonamides bind to the same sites on albumin as unconjugated bilirubin.
*   In neonates, administering these drugs displaces the bilirubin. The highly lipid-soluble, free unconjugated bilirubin crosses the immature Blood-Brain Barrier and deposits in the [[basal ganglia]], causing a severe neurotoxic condition known as [[Pre-Hepatic Jaundice\|kernicterus]] (leading to mental retardation).

**5. Genetic Variations**
*   **Analbuminemia:** A rare autosomal recessive trait resulting in the complete absence of albumin synthesis. Interestingly, affected patients often show only mild edema, as compensatory increases in other plasma proteins (globulins) maintain partial oncotic pressure.
*   **Bisalbuminemia:** A benign genetic variant in which two distinct albumin peaks are observed on serum protein electrophoresis. It has no clinical or pathological consequence.

**6. Therapeutic Uses**
*   Intravenous human albumin is used therapeutically as a plasma volume expander to treat [[hypovolemic shock]], severe burns, and acute hemorrhage.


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
