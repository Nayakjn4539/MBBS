---
status: pending
tags: []
subject: Physiology
topic: Red Blood Cell
up: 430
---
# Post-Hepatic Jaundice

Post-hepatic jaundice, also commonly referred to as [[Post-Hepatic Jaundice|obstructive jaundice]], is a clinical condition resulting from an obstruction to the flow of [[bile]] from the liver into the intestine. Because the obstruction occurs after the liver has already processed [[bilirubin]] (a byproduct of red blood cell destruction), it primarily involves the accumulation of [[Conjugated Billirubin#Conjugated Bilirubin|conjugated bilirubin]] in the bloodstream. 

#### Etiology (Causes)
The condition arises from any physical blockage within the biliary tract or bile ducts. Common causes include:
*   **[[Cholelithiasis|Gallstones]] (Cholelithiasis)**: The most frequent cause, obstructing the common bile duct.
*   **Biliary strictures**: Narrowing of the bile ducts.
*   **Tumors**: Such as pancreatic cancer (especially at the head of the pancreas compressing the sphincter of Oddi) or [[cholangiocarcinoma]]. 
*   **Biliary atresia** or severe [[inflammation]] of the biliary tree.

#### Pathophysiology
1.  **Normal Bilirubin Processing**: Normal senescent red blood cells are destroyed by the reticuloendothelial system, releasing [[Bilirubin Metabolism|unconjugated bilirubin]]. This is transported to the liver, where it is conjugated with [[glucuronic acid]] by the enzyme UDP glucuronyl transferase to form water-soluble conjugated bilirubin.
2.  **The Obstruction**: In post-hepatic jaundice, the conjugated bilirubin is successfully formed by the hepatocytes but cannot reach the intestine due to the blockage in the biliary system.
3.  **Regurgitation**: The accumulated conjugated bilirubin and [[bile salts]] regurgitate back into the hepatic sinusoids and eventually enter the systemic circulation.
4.  **Renal Excretion**: Because conjugated bilirubin is water-soluble, the kidneys excrete the excess pigment into the urine, leading to dark yellow or brown urine (bilirubinuria).
5.  **Absence in Intestine**: Without bile reaching the small intestine, no stercobilinogen is formed. This absence deprives the feces of its normal brown pigment, resulting in characteristic clay-colored stools. 

> [!warning] Diagram Alert
> flowchart showing the breakdown of red blood cells into bilirubin and the subsequent blockage of conjugated bilirubin at the biliary tree leading to systemic regurgitation and renal excretion

#### Clinical Features
*   **Yellowish discoloration**: Affecting the [[sclera]] (icterus), skin, and mucous membranes due to high tissue affinity for bilirubin.
*   **Dark urine**: Resulting from the renal excretion of highly soluble conjugated bilirubin.
*   **Clay-colored stools / Pale feces**: Caused by the complete absence of fecal stercobilinogen.
*   **Pruritus (Severe itching)**: Driven by the abnormal accumulation of bile salts in the blood and their deposition in the skin.
*   **Abdominal pain**: Often present if the obstruction is due to gallstones (biliary colic).

> **Mnemonic for Post-Hepatic Jaundice: DOC**
> **D** - **D**irect bilirubin is high & **D**ark urine 
> **O** - **O**bstruction is the cause
> **C** - **C**lay-colored stools

#### Laboratory Diagnosis
A battery of [[liver function tests]] and biochemical assays helps differentiate post-hepatic jaundice from [[pre-hepatic jaundice]] (hemolytic) and [[hepatic jaundice]].

| Parameter | Finding in Post-Hepatic Jaundice | Pathophysiological Basis |
| :--- | :--- | :--- |
| **Serum Bilirubin** | Increased | Accumulation of conjugated bilirubin in the blood. |
| **[[Bilirubin Metabolism\|Van den Bergh reaction]]** | Direct positive | Indicates a high level of water-soluble, conjugated bilirubin. |
| **Urine Bilirubin** | Present | Conjugated bilirubin freely crosses the [[Role of capillary endothelium, basement membrane, and podocytes#Glomerular Filtration Barrier\|glomerular filtration barrier]]. |
| **Urine Urobilinogen** | Absent | No bilirubin reaches the gut to be converted into urobilinogen. |
| **Fecal Stercobilinogen** | Absent | Leads to pale or clay-colored stools. |
| **Bile salts in urine** | Present | Regurgitation of blocked [[bile acids]] into circulation and subsequent renal excretion. |
| **[[Alkaline Phosphatase]]** | Markedly increased | Enzyme synthesis is upregulated by the biliary epithelium during cholestasis/obstruction. |
| **Serum Transaminases ([[Aspartate transaminase\|AST]]/[[Alanine transaminase\|ALT]])** | Slightly increased or Normal | Minimal hepatocellular damage compared to true hepatic jaundice. |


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
