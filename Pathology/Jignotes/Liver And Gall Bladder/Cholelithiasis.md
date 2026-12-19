---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 658
---

# Cholelithiasis

Cholelithiasis refers to the presence or formation of gallstones (calculi) within the gallbladder or the biliary tract. It is a very common disorder, affecting approximately 10–20% of adult males and 30–40% of adult females. 

---

#### Classification of Gallstones
Based on their composition, gallstones are broadly classified into three major types: Pure, Mixed, and Combined. 

**1. Pure Gallstones (10%)**
These consist predominantly of a single substance and generally do not produce significant inflammatory changes in the gallbladder wall. They are subdivided into:
*   **Cholesterol stones**: Usually solitary, oval, and large (3 cm or more). Hard, smooth, whitish-yellow surface. Cut section shows radiating, glistening crystals. They are typically radiolucent, though 10-20% become radio-opaque if [[calcium carbonate]] is present. Often associated with cholesterolosis (accumulation of cholesterol within mucosal [[macrophages]]).
*   **Pigment stones**: Composed primarily of calcium bilirubinate containing less than 20% [[cholesterol]]. They are multiple, small (<1 cm), jet-black, and mulberry-shaped. They are soft and easily crushed.
*   **Calcium carbonate stones**: Rare, multiple, small, grey-white, faceted, and hard.

**2. Mixed Gallstones (80%)**
The most common type of gallstones. 
*   **Composition**: A variable combination of cholesterol, bile pigment, and calcium carbonate.
*   **Morphology**: Multiple, multifaceted (due to rubbing against each other), and of variable size. Cut section shows a characteristic laminated appearance with alternating dark and pale layers. 
*   **Association**: Invariably associated with [[chronic cholecystitis]].

**3. Combined Gallstones (10%)**
*   **Composition & Morphology**: Occur when a pure stone forms a nucleus with a mixed shell around it, or vice versa. Typically solitary, large, and smooth.
*   **Association**: Usually associated with chronic cholecystitis.

| Type of Gallstone | Frequency | Composition | Gross Appearance | Cut Section (C/S) | Gallbladder Changes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Pure Cholesterol** | ~10% (overall pure) | Mostly cholesterol | Solitary, large, oval, yellow-white | Radiating glistening crystals | Cholesterolosis |
| **Pure Pigment** | ~10% (overall pure) | Bile pigment | Multiple, small, jet-black, mulberry-shaped | Soft, black | No significant change |
| **Pure Calcium Carbonate**| Rare | Calcium carbonate | Multiple, small, grey-white, faceted | Hard | No significant change |
| **Mixed Gallstones** | 80% | Cholesterol, pigment, calcium | Multiple, multifaceted, variable size | Laminated (alternating layers) | Chronic cholecystitis |
| **Combined Gallstones** | 10% | Pure nucleus + mixed shell (or reverse) | Solitary, large, smooth | Nucleus of one type, shell of another | Chronic cholecystitis |

---

#### Pathogenesis of Gallstone Formation

> [!warning] Diagram Alert
> Flowchart depicting the stepwise pathogenesis of cholesterol and pigment gallstone formation

**Pathogenesis of Cholesterol Stones**
Cholesterol is highly insoluble in water and must be made soluble by bile salts and lecithins. Formation of these stones requires four simultaneous defects:
1.  **Supersaturation**: The liver secretes bile that is supersaturated with cholesterol.
2.  **Microprecipitation (Nucleation)**: Establishment of nucleation sites by the microprecipitation of calcium salts.
3.  **Mucous hypersecretion**: The gallbladder mucosa hypersecretes mucus, trapping the crystals and enhancing their aggregation into stones.
4.  **Gallbladder hypomotility**: Biliary stasis promotes continuous nucleation and stone growth. 

*Mnemonic for Cholesterol Stone Risk Factors:* **The 4 F's**
*   **F**emale
*   **F**at (Obesity)
*   **F**orty (Middle age)
*   **F**ertile (Pregnancy / Estrogen exposure)

**Pathogenesis of Pigment Stones**
Pigment stones form when there is an excess of unconjugated [[bilirubin]] in the biliary tree. Key mechanisms include:
1.  **Intravascular Haemolysis**: Chronic hemolytic conditions (e.g., sickle cell anaemia, thalassaemia) lead to high levels of unconjugated bilirubin excreted into the bile.
2.  **Biliary Tract Infections**: Infections by organisms (e.g., *[[Escherichia coli]]*, or parasites like *[[Clonorchis sinensis]]* and *[[Ascaris lumbricoides]]*) release microbial beta-glucuronidase. This enzyme hydrolyzes soluble bilirubin glucuronides back into insoluble unconjugated bilirubin.
3.  **Alcoholic Cirrhosis**: Leads to increased pigment load and impaired hepatic secretion mechanics.

*Mnemonic for Pigment Stone Causes:* **HAP**py stones are black
*   **H**aemolysis (chronic)
*   **A**lcoholic cirrhosis
*   **P**arasitic/Bacterial infections of the biliary tract

---

#### Complications and Clinical Features

While many gallstones remain clinically "silent" (asymptomatic), they can migrate or cause irritation, leading to severe clinical consequences:
1.  **Biliary Colic**: Intense, spasmodic pain in the right upper quadrant or epigastrium caused by a stone lodging in the cystic duct or common bile duct.
2.  **[[Acute Cholecystitis]]** and **Chronic Cholecystitis**: Inflammation of the gallbladder wall, frequently superimposed with bacterial infection.
3.  **Empyema of the Gallbladder**: Complete obstruction of the cystic duct leading to a lumen filled with purulent exudate (pus).
4.  **[[Mucocele]] (Hydrops)**: Distension of the gallbladder by clear, watery mucinous secretions due to an impacted stone in the neck of the gallbladder.
5.  **[[Post-Hepatic Jaundice|Obstructive Jaundice]]**: Occurs if a stone migrates and obstructs the common bile duct (Choledocholithiasis).
6.  **[[Acute Pancreatitis]]**: Occurs if a stone blocks the ampulla of Vater, causing reflux of bile into the pancreatic duct.
7.  **Gallbladder Carcinoma**: Long-standing cholelithiasis (especially mixed stones) is a major risk factor for neoplastic transformation.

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
